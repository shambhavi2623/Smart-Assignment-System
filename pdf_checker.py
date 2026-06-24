import fitz

def extract_pdf_text(pdf_path):

    try:

        doc = fitz.open(pdf_path)

        text = ""

        for page in doc:
            text += page.get_text()

        return text.strip()

    except:
        return None