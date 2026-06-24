# analysis.py
import cv2
import numpy as np
import pytesseract
from pdf2image import convert_from_path
from difflib import SequenceMatcher
import imagehash
from PIL import Image

POPPLER_PATH = r"D:\Downloads\Release-26.02.0-0\poppler-26.02.0\Library\bin"
TESSERACT_CMD = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

pytesseract.pytesseract.tesseract_cmd = TESSERACT_CMD


def pdf_to_images(pdf_path, max_pages=4):
    pages = convert_from_path(
        pdf_path,
        first_page=1,
        last_page=max_pages,
        poppler_path=POPPLER_PATH,
        dpi=200
    )
    result = []
    for page in pages:
        img = np.array(page)
        gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
        upscaled = cv2.resize(gray, None, fx=1.5, fy=1.5, interpolation=cv2.INTER_CUBIC)
        _, thresh = cv2.threshold(upscaled, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        result.append({
            "gray": gray,
            "thresh": thresh
        })
    return result


def check_header_crop(gray_page):
    top_strip = gray_page[0:15, :]
    std_dev = float(np.std(top_strip))
    mean_val = float(np.mean(top_strip))
    is_cropped = std_dev < 8 and mean_val > 240
    return is_cropped, std_dev, mean_val


def check_natural_margin(gray_page):
    h, w = gray_page.shape
    left_strip = gray_page[:, 0:20]
    right_strip = gray_page[:, w-20:]
    left_mean = float(np.mean(left_strip))
    right_mean = float(np.mean(right_strip))
    has_natural_margin = left_mean < 245 or right_mean < 245
    return has_natural_margin


def check_header_presence(gray_page):
    h, w = gray_page.shape
    header_region = gray_page[0:int(h * 0.22), :]
    total_pixels = header_region.size
    dark_pixels = int(np.sum(header_region < 240))
    density = dark_pixels / total_pixels
    has_header = density > 0.05
    return has_header, round(density, 4)


def check_histogram_naturalness(gray_page):
    hist = cv2.calcHist([gray_page], [0], None, [256], [0, 256])
    hist = hist.flatten() / hist.sum()
    white_ratio = float(np.sum(hist[220:]))
    dark_ratio = float(np.sum(hist[:80]))
    is_natural = white_ratio > 0.55 and dark_ratio > 0.02
    return is_natural, round(white_ratio, 3), round(dark_ratio, 3)


def check_blank(gray_page, ocr_text=""):
    _, binary = cv2.threshold(gray_page, 180, 255, cv2.THRESH_BINARY_INV)
    total = binary.size
    ink_pixels = int(np.sum(binary > 0))
    ink_ratio = ink_pixels / total
    ocr_blank = len(ocr_text.strip()) < 30
    is_blank = ink_ratio < 0.02 or ocr_blank
    return is_blank, round(ink_ratio, 4)


def compute_phash(pages, num_pages=2):
    hashes = []
    for page in pages[:num_pages]:
        pil_img = Image.fromarray(page["gray"])
        h = imagehash.phash(pil_img, hash_size=16)
        hashes.append(h)
    return hashes


def phash_similarity(hashes1, hashes2):
    if not hashes1 or not hashes2:
        return 0.0
    scores = []
    for h1, h2 in zip(hashes1, hashes2):
        diff = h1 - h2
        max_dist = 256
        similarity = (1 - diff / max_dist) * 100
        scores.append(similarity)
    return round(sum(scores) / len(scores), 1)


def orb_similarity(pages1, pages2):
    orb = cv2.ORB_create(nfeatures=500)
    bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
    scores = []
    pairs = min(len(pages1), len(pages2), 2)
    for i in range(pairs):
        img1 = pages1[i]["gray"]
        img2 = pages2[i]["gray"]
        h = min(img1.shape[0], img2.shape[0])
        w = min(img1.shape[1], img2.shape[1])
        img1 = cv2.resize(img1, (w, h))
        img2 = cv2.resize(img2, (w, h))
        kp1, des1 = orb.detectAndCompute(img1, None)
        kp2, des2 = orb.detectAndCompute(img2, None)
        if des1 is None or des2 is None or len(des1) < 10 or len(des2) < 10:
            scores.append(0.0)
            continue
        matches = bf.match(des1, des2)
        good = [m for m in matches if m.distance < 50]
        ratio = len(good) / max(len(kp1), len(kp2))
        scores.append(min(ratio * 200, 100))
    return round(sum(scores) / len(scores), 1) if scores else 0.0


def extract_text(pages):
    full_text = ""
    for page in pages[:3]:
        text = pytesseract.image_to_string(page["thresh"], lang="eng")
        full_text += text + " "
    return " ".join(full_text.lower().split())


def text_similarity(text1, text2):
    if not text1 or not text2 or len(text1) < 30 or len(text2) < 30:
        return 0.0
    return round(SequenceMatcher(None, text1, text2).ratio() * 100, 1)


def compare_body_only(pages1, pages2):
    scores = []
    for i in range(min(len(pages1), len(pages2), 2)):
        img1 = pages1[i]["gray"]
        img2 = pages2[i]["gray"]
        h = min(img1.shape[0], img2.shape[0])
        w = min(img1.shape[1], img2.shape[1])
        body1 = cv2.resize(img1[int(h*0.25):, :], (400, 500))
        body2 = cv2.resize(img2[int(h*0.25):, :], (400, 500))
        h1 = imagehash.phash(Image.fromarray(body1), hash_size=16)
        h2 = imagehash.phash(Image.fromarray(body2), hash_size=16)
        diff = h1 - h2
        sim = (1 - diff / 256) * 100
        scores.append(sim)
    return round(sum(scores) / len(scores), 1) if scores else 0.0


def detect_header_edit(pages_new, pages_other):
    full_hashes_new = compute_phash(pages_new)
    full_hashes_other = compute_phash(pages_other)
    full_sim = phash_similarity(full_hashes_new, full_hashes_other)
    body_sim = compare_body_only(pages_new, pages_other)
    header_was_edited = body_sim >= 85 and full_sim < 75
    return header_was_edited, body_sim, full_sim


def analyze_pdf(pdf_path):
    pages = pdf_to_images(pdf_path)
    if not pages:
        return None

    first_page = pages[0]["gray"]

    is_cropped, crop_std, crop_mean = check_header_crop(first_page)
    has_natural_margin = check_natural_margin(first_page)
    has_header, header_density = check_header_presence(first_page)
    is_natural_histogram, white_ratio, dark_ratio = check_histogram_naturalness(first_page)
    ocr_text = extract_text(pages)
    is_blank, ink_ratio = check_blank(first_page, ocr_text)
    phashes = compute_phash(pages)

    return {
        "pages": pages,
        "is_cropped": is_cropped,
        "crop_std": crop_std,
        "has_natural_margin": has_natural_margin,
        "has_header": has_header,
        "header_density": header_density,
        "is_natural_histogram": is_natural_histogram,
        "white_ratio": white_ratio,
        "dark_ratio": dark_ratio,
        "is_blank": is_blank,
        "ink_ratio": ink_ratio,
        "ocr_text": ocr_text,
        "phashes": phashes,
        "pdf_path": pdf_path
    }


def compare_against_others(new_analysis, other_analyses):
    results = []
    for other in other_analyses:
        other_a = other["analysis"]

        ph_score = phash_similarity(new_analysis["phashes"], other_a["phashes"])
        orb_score = orb_similarity(new_analysis["pages"], other_a["pages"])
        ocr_score = text_similarity(new_analysis["ocr_text"], other_a["ocr_text"])
        combined = (ph_score * 0.45) + (orb_score * 0.35) + (ocr_score * 0.20)

        header_edited, body_sim, full_sim = detect_header_edit(
            new_analysis["pages"],
            other_a["pages"]
        )

        results.append({
            "roll_no": other["roll_no"],
            "name": other["name"],
            "phash_score": ph_score,
            "orb_score": orb_score,
            "ocr_score": ocr_score,
            "combined_score": round(combined, 1),
            "header_edited": header_edited,
            "body_sim": body_sim,
            "full_sim": full_sim
        })

    results.sort(key=lambda x: x["combined_score"], reverse=True)
    return results


def generate_suspicion(new_analysis, comparison_results):
    risk_score = 0
    reasons = []
    top_similarity = 0.0

    # Blank
    if new_analysis["is_blank"]:
        risk_score += 5
        reasons.append("Blank or Empty Assignment Submitted")

    # Cropped header
    if new_analysis["is_cropped"]:
        risk_score += 4
        reasons.append("Header Region Appears Cropped (top edge is unnaturally clean)")

    # Missing header
    if not new_analysis["has_header"]:
        risk_score += 4
        reasons.append("Header Section Missing — Student Identity Not Visible")

    # Unusual margins
    if not new_analysis["has_natural_margin"]:
        risk_score += 1
        reasons.append("Page Margins Unusually Uniform — Possible Digital Crop")

    # NOTE: is_natural_histogram is calculated but intentionally
    # not added to risk score or reasons per user requirement

    # Cross-student similarity
    if comparison_results:
        best = comparison_results[0]
        top_similarity = best["combined_score"]
        name = best["name"]
        roll = best["roll_no"]

        if best["header_edited"]:
            risk_score += 7
            reasons.append(
                f"Header Appears Edited — {name}'s Assignment Body Matches {best['body_sim']}% but Header Differs"
            )

        if top_similarity >= 85:
            risk_score += 9
            reasons.append(
                f"{name}'s Assignment ({roll}) is {top_similarity}% Similar — Likely Identical Submission"
            )
        elif top_similarity >= 65:
            risk_score += 4
            reasons.append(
                f"{name}'s Assignment ({roll}) is {top_similarity}% Similar — Possible Copied Assignment"
            )
        elif top_similarity >= 45:
            risk_score += 2
            reasons.append(
                f"{name}'s Assignment ({roll}) is {top_similarity}% Similar — Moderate Resemblance"
            )

    if not reasons:
        reasons.append("No Issues Found")

    if risk_score >= 8:
        suspicion = "Highly Suspicious"
    elif risk_score >= 4:
        suspicion = "Suspicious"
    else:
        suspicion = "Safe"

    reason_str = " | ".join(reasons)
    return suspicion, reason_str, top_similarity