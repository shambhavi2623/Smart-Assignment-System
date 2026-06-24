
import customtkinter as ctk
from tkinter import messagebox, filedialog
from database import (
    verify_student_login,
    add_assignment,
    get_assignments,
    get_courses_batches_sections,
    get_teacher_assignments,
    submit_assignment,
    get_student_submissions,
    delete_submission,
    get_subject_submissions,
    delete_assignment,
    update_assignment,
    update_marks
)
from datetime import datetime
import shutil
import os
# =========================================================
# APP SETTINGS
# =========================================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")


# =========================================================
# MAIN APPLICATION
# =========================================================

class SmartAssignmentApp(ctk.CTk):

    def __init__(self):

        super().__init__()

        # ---------------- WINDOW ---------------- #

        self.title("Smart Assignment System")

        self.geometry("1400x850")

        self.minsize(1200, 750)

        self.configure(fg_color="#151925")

        # ---------------- SESSION ---------------- #

        self.current_student = None

        self.page_history = []

        # ---------------- MAIN FRAME ---------------- #

        self.main_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        self.main_frame.pack(fill="both", expand=True)

        # ---------------- OPEN HOME ---------------- #

        self.show_home_page()

    # =========================================================
    # CLEAR FRAME
    # =========================================================

    def clear_frame(self):

        for widget in self.main_frame.winfo_children():
            widget.destroy()

    # =========================================================
    # TOP NAVIGATION BAR
    # =========================================================

    def create_top_navbar(self, title_text):

        navbar = ctk.CTkFrame(
            self.main_frame,
            height=70,
            fg_color="#1E2433",
            corner_radius=0
        )

        navbar.pack(fill="x")

        # ---------------- LEFT BUTTONS ---------------- #

        left_frame = ctk.CTkFrame(
            navbar,
            fg_color="transparent"
        )

        left_frame.pack(side="left", padx=20)

        home_btn = ctk.CTkButton(
            left_frame,
            text="Home",
            width=100,
            height=40,
            fg_color="#5E60CE",
            hover_color="#4B4DA8",
            command=self.show_home_page
        )

        home_btn.pack(side="left", padx=5, pady=15)

        back_btn = ctk.CTkButton(
            left_frame,
            text="Back",
            width=100,
            height=40,
            fg_color="#495057",
            hover_color="#343A40",
            command=self.go_back
        )

        back_btn.pack(side="left", padx=5)

        refresh_btn = ctk.CTkButton(
            left_frame,
            text="Refresh",
            width=100,
            height=40,
            fg_color="#00B4D8",
            hover_color="#0096C7",
            command=self.refresh_page
        )

        refresh_btn.pack(side="left", padx=5)

        # ---------------- TITLE ---------------- #

        title = ctk.CTkLabel(
            navbar,
            text=title_text,
            font=("Arial", 28, "bold")
        )

        title.place(relx=0.5, rely=0.5, anchor="center")

        # ---------------- LOGOUT ---------------- #

        logout_btn = ctk.CTkButton(
            navbar,
            text="Logout",
            width=120,
            height=40,
            fg_color="#D00000",
            hover_color="#9D0208",
            command=self.show_home_page
        )

        logout_btn.pack(side="right", padx=20)

    # =========================================================
    # BACK FUNCTION
    # =========================================================

    def go_back(self):

     if len(self.page_history) > 0:

        previous_page = self.page_history.pop()

        previous_page()

    # =========================================================
    # REFRESH FUNCTION
    # =========================================================

    def refresh_page(self):

        current_widgets = self.main_frame.winfo_children()

        if current_widgets:
            self.update()

    # =========================================================
    # HOME PAGE
    # =========================================================

    def show_home_page(self):

        self.clear_frame()

        # ---------------- TOP BAR ---------------- #

        top_bar = ctk.CTkFrame(
            self.main_frame,
            height=80,
            fg_color="#1E2433",
            corner_radius=0
        )

        top_bar.pack(fill="x")

        title = ctk.CTkLabel(
            top_bar,
            text="SMART ASSIGNMENT SYSTEM",
            font=("Arial", 34, "bold"),
            text_color="#FFFFFF"
        )

        title.pack(pady=18)

        # ---------------- CENTER FRAME ---------------- #

        center_frame = ctk.CTkFrame(
            self.main_frame,
            fg_color="transparent"
        )

        center_frame.pack(expand=True)

        subtitle = ctk.CTkLabel(
            center_frame,
            text="Assignment Submission & Validation Platform",
            font=("Arial", 22),
            text_color="#C9D1E3"
        )

        subtitle.pack(pady=(10, 50))

        welcome_text = ctk.CTkLabel(
            center_frame,
            text=(
                "Welcome to the Smart Assignment System"
            ),
            font=("Arial", 18),
            text_color="#ADB5BD",
            justify="center"
        )

        welcome_text.pack(pady=(0, 35))
        
        select_label = ctk.CTkLabel(
            center_frame,
            text="Select a Role:",
            font=("Arial", 24, "bold"),
            text_color="#C9D1E3"
        )

        select_label.pack(pady=(10, 20))
        
        # ---------------- CARD FRAME ---------------- #

        card_frame = ctk.CTkFrame(
            center_frame,
            width=900,
            height=350,
            fg_color="#1E2433",
            corner_radius=30
        )

        card_frame.pack()

        card_frame.pack_propagate(False)

        # ---------------- STUDENT CARD ---------------- #

        student_card = ctk.CTkFrame(
            card_frame,
            width=320,
            height=240,
            fg_color="#273043",
            corner_radius=25
        )

        student_card.place(x=90, y=60)

        student_label = ctk.CTkLabel(
            student_card,
            text="STUDENT",
            font=("Arial", 30, "bold")
        )

        student_label.pack(pady=(35, 20))

        student_btn = ctk.CTkButton(
            student_card,
            text="Open Login",
            width=220,
            height=55,
            font=("Arial", 20, "bold"),
            fg_color="#5E60CE",
            hover_color="#4B4DA8",
            corner_radius=18,
            command=self.show_student_login
        )

        student_btn.pack(pady=25)
        # ---------------- TEACHER CARD ---------------- #

        teacher_card = ctk.CTkFrame(
            card_frame,
            width=320,
            height=240,
            fg_color="#273043",
            corner_radius=25
        )

        teacher_card.place(x=490, y=60)

        teacher_label = ctk.CTkLabel(
            teacher_card,
            text="TEACHER",
            font=("Arial", 30, "bold")
        )

        teacher_label.pack(pady=(35, 20))

        teacher_btn = ctk.CTkButton(
            teacher_card,
            text="Open Login",
            width=220,
            height=55,
            font=("Arial", 20, "bold"),
            fg_color="#00B4D8",
            hover_color="#0096C7",
            corner_radius=18,
            command=self.show_teacher_login
        )

        teacher_btn.pack(pady=25)

        student_card.pack_propagate(False)
        teacher_card.pack_propagate(False)
        
    # =========================================================
    # STUDENT LOGIN PAGE
    # =========================================================

    def show_student_login(self):

        self.page_history.append(self.show_home_page)
        self.clear_frame()

        login_frame = ctk.CTkFrame(
            self.main_frame,
            width=500,
            height=500,
            fg_color="#1E2433",
            corner_radius=30
        )

        login_frame.place(relx=0.5, rely=0.5, anchor="center")

        login_frame.pack_propagate(False)

        title = ctk.CTkLabel(
            login_frame,
            text="Student Login",
            font=("Arial", 35, "bold")
        )

        title.pack(pady=(40, 30))

        # ---------------- ROLL NO ---------------- #

        roll_label = ctk.CTkLabel(
            login_frame,
            text="Roll Number",
            font=("Arial", 18)
        )

        roll_label.pack(anchor="w", padx=70)

        self.roll_entry = ctk.CTkEntry(
            login_frame,
            width=350,
            height=50,
            corner_radius=15,
            font=("Arial", 16)
        )

        self.roll_entry.pack(pady=(8, 25))

        # ---------------- DOB ---------------- #

        dob_label = ctk.CTkLabel(
            login_frame,
            text="Date Of Birth (DD/MM/YYYY)",
            font=("Arial", 18)
        )

        dob_label.pack(anchor="w", padx=70)

        self.dob_entry = ctk.CTkEntry(
            login_frame,
            width=350,
            height=50,
            corner_radius=15,
            font=("Arial", 16)
        )

        self.dob_entry.pack(pady=(8, 35))
        
        self.roll_entry.bind(
            "<Return>",
            lambda event: self.dob_entry.focus()
        )

        self.dob_entry.bind(
            "<Return>",
            lambda event: self.student_login()
)

        # ---------------- LOGIN BUTTON ---------------- #

        login_btn = ctk.CTkButton(
            login_frame,
            text="Login",
            width=250,
            height=55,
            font=("Arial", 20, "bold"),
            fg_color="#5E60CE",
            hover_color="#4B4DA8",
            corner_radius=18,
            command=self.student_login
        )

        login_btn.pack()

        # ---------------- BACK BUTTON ---------------- #

        back_btn = ctk.CTkButton(
            login_frame,
            text="Back",
            width=120,
            height=40,
            fg_color="#495057",
            hover_color="#343A40",
            command=self.show_home_page
        )

        back_btn.pack(pady=25)

    # =========================================================
    # STUDENT LOGIN FUNCTION
    # =========================================================

    def student_login(self):

        roll_no = self.roll_entry.get().strip()

        dob = self.dob_entry.get().strip()

        student = verify_student_login(roll_no, dob)

        if student:

            self.current_student = student

            messagebox.showinfo(
                "Success",
                "Login Successful"
            )

            self.show_student_dashboard()

        else:

            messagebox.showerror(
                "Error",
                "Invalid Roll Number or DOB"
            )

    # =========================================================
    # STUDENT DASHBOARD
    # =========================================================

    def show_student_dashboard(self):

        self.clear_frame()

        self.create_top_navbar("Student Dashboard")

        content_frame = ctk.CTkFrame(
            self.main_frame,
            fg_color="transparent"
        )

        content_frame.pack(fill="both", expand=True, padx=30, pady=30)

        # ---------------- LEFT PANEL ---------------- #

        left_panel = ctk.CTkFrame(
            content_frame,
            width=420,
            fg_color="#1E2433",
            corner_radius=25
        )

        left_panel.pack(side="left", fill="y", padx=(0, 25))

        left_panel.pack_propagate(False)

        info_title = ctk.CTkLabel(
            left_panel,
            text="Student Information",
            font=("Arial", 28, "bold")
        )

        info_title.pack(pady=30)

        student = self.current_student

        info_text = f"""

Name : {student[1]}

Roll No : {student[0]}

DOB : {student[2]}

Course : {student[3]}

Batch : {student[4]}
"""

        info_label = ctk.CTkLabel(
            left_panel,
            text=info_text,
            justify="left",
            font=("Arial", 20)
        )

        info_label.pack(pady=20)

        # ---------------- RIGHT PANEL ---------------- #

        right_panel = ctk.CTkFrame(
            content_frame,
            fg_color="#1E2433",
            corner_radius=25
        )

        right_panel.pack(side="right", fill="both", expand=True)

        subject_title = ctk.CTkLabel(
            right_panel,
            text="Available Subjects",
            font=("Arial", 30, "bold")
        )

        subject_title.pack(pady=30)

        student = self.current_student

        course = student[3]

        batch = student[4]

        section = student[5]

        assignments = get_assignments(
                course,
                batch,
                section
)     
        section_label = ctk.CTkLabel(
            left_panel,
            text=f"Section : {section}",
            font=("Arial", 18)
        )

        section_label.pack(anchor="w", padx=35, pady=10)

        if len(assignments) == 0:

            no_subject = ctk.CTkLabel(
                right_panel,
                text="No Assignments Added Yet",
                font=("Arial", 22),
                text_color="#ADB5BD"
            )

            no_subject.pack(pady=100)

        else:
            
            shown_subjects = []

            for assignment in assignments:
                subject = assignment[2]
                if subject in shown_subjects:
                  continue

                shown_subjects.append(subject)

                assignment_name = assignment[3]

                subject_btn = ctk.CTkButton(
                    right_panel,
                    text= subject, 
                    width=400,
                    height=80,
                    font=("Arial", 18, "bold"),
                    fg_color="#5E60CE",
                    hover_color="#4B4DA8",
                    corner_radius=18,
                    command=lambda s=subject: self.show_subject_assignments(s)
                )

                subject_btn.pack(pady=15)
                
        #==========================================================
        # SHOW SUBJECT ASSIGNMENTS
        #==========================================================
        
    def show_subject_assignments(self, subject):
        
        self.page_history.append(self.show_student_dashboard)

        self.clear_frame()

        self.create_top_navbar(subject)

        content_frame = ctk.CTkFrame(
         self.main_frame,
         fg_color="transparent"
)

        content_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=25
        )

        left_panel = ctk.CTkScrollableFrame(
            content_frame,
            fg_color="#1E2433",
            corner_radius=20
        )

        left_panel.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 15)
        )

        right_panel = ctk.CTkScrollableFrame(
            content_frame,
            fg_color="#1E2433",
            corner_radius=20
        )

        right_panel.pack(
            side="right",
            fill="both",
            expand=True
)
        available_title = ctk.CTkLabel(
            left_panel,
            text="Available Assignments",
            font=("Arial", 28, "bold")
        )

        available_title.pack(pady=20)

        submitted_title = ctk.CTkLabel(
            right_panel,
            text="Uploaded Assignments",
            font=("Arial", 28, "bold")
        )

        submitted_title.pack(pady=20)
    

        student = self.current_student

        course = student[3]
        batch = student[4]
        section = student[5]

        assignments = get_assignments(
            course,
            batch,
            section
    )
        
        submissions = get_student_submissions(
            self.current_student[0]
)
        for submission in submissions:

            submitted_assignment_id = submission[1]

            pdf_path = submission[3]
            submission_id = submission[0]
            submitted_time = submission[4]

            for assignment in assignments:

                if assignment[0] != submitted_assignment_id:
                    continue
                
                if assignment[2] != subject:
                    continue

                submitted_name = assignment[3]
                
                deadline = assignment[4]

                deadline_date = datetime.strptime(
                    deadline,
                    "%d/%m/%Y %H:%M"
                )

                current_date = datetime.now()

                deadline_passed = current_date > deadline_date

                submitted_card = ctk.CTkFrame(
                    right_panel,
                    fg_color="#3A3D46",
                    corner_radius=15
                )

                submitted_card.pack(
                    fill="x",
                    padx=15,
                    pady=10
                )

                submitted_label = ctk.CTkLabel(
                    submitted_card,
                    text=f"{submitted_name}\n{submitted_time}",
                    justify="left",
                    font=("Arial", 16)
                )

                submitted_label.pack(
                    side="left",
                    padx=15,
                    pady=15
                )
                
                view_btn = ctk.CTkButton(
                    submitted_card,
                    text="View",
                    width=100,
                    fg_color="#00B4D8",
                    hover_color="#0096C7",
                    command=lambda p=pdf_path: os.startfile(p)
            )

                view_btn.pack(
                    side="right",
                    padx=15
                )
                
                delete_btn = ctk.CTkButton(
                    submitted_card,
                    text="Locked" if deadline_passed else "Delete",
                    width=100,
                    fg_color="#D00000",
                    hover_color="#9D0208",
                    command=None if deadline_passed else
                    lambda s=submission_id, sub=subject:
                    self.remove_submission(s, sub)      
        )
                delete_btn.pack(
                    side="right",
                    padx=10
                )


        for assignment in assignments:

            if assignment[2] != subject:
                continue

            teacher_name = assignment[1]
            assignment_name = assignment[3]

            deadline = assignment[4]
            
            deadline_date = datetime.strptime(
                deadline,
                "%d/%m/%Y %H:%M"
            )

            current_date = datetime.now()

            deadline_passed = current_date > deadline_date

            total_marks = assignment[5]

            card = ctk.CTkFrame(
                    left_panel,
                    fg_color="#1E2433",
                    corner_radius=20
                )

            card.pack(
                    fill="x",
                    pady=15,
                    padx=10
                )

            title = ctk.CTkLabel(
                    card,
                    text=assignment_name,
                    font=("Arial", 24, "bold")
                )

            title.pack(anchor="w", padx=20, pady=(20, 10))

            info = ctk.CTkLabel(
                    card,
                    text=f"Teacher: {teacher_name}\nDeadline: {deadline}\nMarks: {total_marks}",
                    justify="left",
                    font=("Arial", 18)
                )

            info.pack(anchor="w", padx=20)

            status_label = ctk.CTkLabel(
                    card,
                    text="Status : Deadline Passed"
                        if deadline_passed
                        else "Status : Pending",
                    text_color="#D00000" if deadline_passed else "#00B4D8",
                    font=("Arial", 16)
                )

            status_label.pack(
                    anchor="w",
                    padx=20,
                    pady=(0, 10)
                )

            already_submitted = any(
            submission[1] == assignment[0]
            for submission in submissions
        )

            upload_btn = ctk.CTkButton(
                    card,
                    text=
                        "Already Submitted"
                        if already_submitted
                        else
                        "Deadline Passed"
                        if deadline_passed
                        else
                        "Select PDF",
                    width=180,
                    height=45,
                    fg_color="#495057" if already_submitted else "#00B4D8",
                    hover_color="#495057" if already_submitted else "#0096C7",
                    command=None
                    if already_submitted or deadline_passed
                    else
                    lambda current_assignment=assignment:
                    self.upload_assignment(current_assignment)
                )

            upload_btn.pack(
                        anchor="e",
                        padx=20,
                        pady=20
                    )
    
    def upload_assignment(self, assignment):
        from analysis import analyze_pdf, compare_against_others, generate_suspicion

        file_path = filedialog.askopenfilename(
            filetypes=[("PDF Files", "*.pdf")]
        )
        if not file_path:
            return
        
        file_size_mb = os.path.getsize(file_path) / (1024 * 1024)

        if file_size_mb > 5:

            messagebox.showerror(
                "Error",
                "PDF exceeds size limit of 5 MB"
            )

            return

        assignment_id = assignment[0]
        subject = assignment[2]
        assignment_name = assignment[3]
        student_id = self.current_student[0]
        submitted_at = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

        loading = ctk.CTkLabel(
            self.main_frame,
            text="Analyzing submission, please wait...",
            font=("Arial", 18),
            text_color="#00B4D8"
        )
        loading.pack(pady=10)
        self.update()

        new_analysis = analyze_pdf(file_path)

        # Get all other students' submissions for this same assignment
        all_submissions = get_subject_submissions(subject)
        other_analyses = []

        for sub in all_submissions:
            other_roll = sub[1]
            other_assignment_name = sub[5]
            other_pdf_path = sub[2]

            if other_roll == student_id:
                continue
            if other_assignment_name != assignment_name:
                continue

            try:
                other_a = analyze_pdf(other_pdf_path)
                if other_a:
                    other_analyses.append({
                        "roll_no": other_roll,
                        "name": sub[0],
                        "analysis": other_a
                    })
            except Exception:
                continue

        comparison_results = compare_against_others(new_analysis, other_analyses)
        suspicion, reason_str, top_similarity = generate_suspicion(
            new_analysis, comparison_results
        )

        # Save PDF to submissions folder so path stays valid
        os.makedirs("submissions", exist_ok=True)
        dest_path = os.path.join(
            "submissions",
            f"{student_id}_{assignment_id}_{datetime.now().strftime('%Y%m%d%H%M%S')}.pdf"
        )
        shutil.copy(file_path, dest_path)

        submit_assignment(
            assignment_id,
            student_id,
            dest_path,
            submitted_at,
            suspicion,
            reason_str,
            top_similarity
        )

        loading.destroy()

        messagebox.showinfo(
            "Uploaded",
            f"Assignment Uploaded\nSuspicion: {suspicion}"
        )

        self.show_subject_assignments(subject)
        
    def remove_submission(self, submission_id, subject):
        
        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this assignment?"
        )

        if not confirm:
            return

        delete_submission(submission_id)

        messagebox.showinfo(
            "Deleted",
            "Submission Removed"
        )

        self.clear_frame()

        self.show_subject_assignments(subject)
        
        #==========================================================
        # SHOW ASSIGNMENT REVIEW PAGE           
        #==========================================================
        
    def show_assignment_reviews(self, subject):

        self.page_history.append(self.show_teacher_dashboard)

        self.clear_frame()

        self.create_top_navbar(subject)

        title = ctk.CTkLabel(
            self.main_frame,
            text=f"{subject} Assignment Reviews",
            font=("Arial", 32, "bold")
        )

        title.pack(pady=20)

        table_frame = ctk.CTkScrollableFrame(
            self.main_frame,
            fg_color="#1E2433",
            corner_radius=20
        )

        table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        header = ctk.CTkFrame(
            table_frame,
            fg_color="#3A3D46",
            corner_radius=10
        )

        header.pack(
            fill="x",
            pady=(0, 10)
        )

        columns = [
            ("Student Name", 180),
            ("Roll No", 140),
            ("Uploaded File", 150),
            ("Time Stamp", 170),
            ("Suspicion", 200),
            ("Marks", 80),
            ("Similarity", 100),
            ("Actions", 180)
        ]
        
        for text, width in columns:

            label = ctk.CTkLabel(
                header,
                text=text,
                width=width,
                font=("Arial", 16, "bold")
            )

            label.pack(
                side="left",
                padx=5,
                pady=15
            )
                    
        assignments = get_assignments(
            self.logged_course,
            self.logged_batch,
            self.logged_section
        )
                    
        submissions = get_subject_submissions(subject)
        all_texts = []
        for submission in submissions:

            student_name = submission[0]

            roll_no = submission[1]

            pdf_path = submission[2]

            submitted_time = submission[3]
            
            marks = submission[4]
            
            assignment_name = submission[5]

            for assignment in assignments:

                if assignment[3] == assignment_name:

                    deadline = assignment[4]

                    total_marks = assignment[5]

                    break

            display_marks = marks if marks != 0 else total_marks
               
            deadline_date = datetime.strptime(
                    deadline,
                    "%d/%m/%Y %H:%M"
                )

            current_date = datetime.now()

            deadline_passed = current_date > deadline_date

            auto_marks = total_marks

            if deadline_passed:

                    auto_marks = 0
        
            submission_id = submission[9]

            row = ctk.CTkFrame(
                table_frame,
                fg_color="#2C2F33",
                corner_radius=10
            )

            row.pack(
                fill="x",
                pady=5
            )
            
            suspicion = submission[6]

            reason = submission[7]

            similarity = submission[8]
                        

            values = [
            (student_name, 180),
            (roll_no, 140),
            ("PDF File", 150),
            (submitted_time, 170)
        ]

            for text, width in values:

                label = ctk.CTkLabel(
                    row,
                    text=text,
                    width=width,
                    font=("Arial", 14)
                )

                label.pack(
                    side="left",
                    padx=5,
                    pady=15
                )

            
            if suspicion == "Safe":

                suspicion_btn = ctk.CTkButton(
                    row,
                    text=suspicion,
                    width=200,
                    fg_color="#03920A",
                    hover_color="#03920A",
                    text_color="white",
                    state="disabled"
                )

            else:

                suspicion_btn = ctk.CTkButton(
                    row,
                    text=suspicion,
                    width=200,
                    fg_color="#D00000",
                    hover_color="#9D0208",
                    command=lambda r=reason:
                    self.show_suspicion_popup(r)
                )

            suspicion_btn.pack(
                side="left",
                padx=5
            )
            
            marks_label = ctk.CTkLabel(
                row,
                text=str(display_marks),
                width=80,
                font=("Arial", 16)
            )

            marks_label.pack(
                side="left",
                padx=5
            )
            
            sim_text = f"{similarity:.0f}%" if similarity and similarity > 0 else "—"
            sim_color = "#D00000" if similarity and similarity >= 65 else "#AAAAAA"

            ctk.CTkLabel(
                row,
                text=sim_text,
                width=100,
                font=("Arial", 14),
                text_color=sim_color
            ).pack(side="left", padx=5)

            view_btn = ctk.CTkButton(
                row,
                text="View",
                width=80,
                fg_color="#00B4D8",
                command=lambda p=pdf_path: os.startfile(p)
            )

            view_btn.pack(
                side="left",
                padx=5
            )
            
            marks_btn = ctk.CTkButton(
                row,
                text="Marks",
                width=80,
                fg_color="#24079A",
                hover_color="#1E057B",
                command=lambda s=submission_id:
                self.give_marks(s)
            )

            marks_btn.pack(
                side="left",
                padx=5
)
            
        #========================================================
        # GIVE MARKS PAGE   
        #========================================================
            
    def give_marks(self, submission_id):

            marks = ctk.CTkInputDialog(
                text="Enter Marks",
                title="Marks"
            ).get_input()

            if not marks:
                return
            update_marks(submission_id, marks)
            
            messagebox.showinfo(
                "Success",
                "Marks Updated"
            )

            self.show_submitted_assignments()
            
#========================================================
        # SHOW SUSPICION REASON POPUP   
#========================================================
    def show_suspicion_popup(self, reason):
        popup = ctk.CTkToplevel(self)
        popup.title("Detected Issues")
        popup.geometry("600x420")
        popup.grab_set()

        ctk.CTkLabel(
            popup,
            text="Detected Issues",
            font=("Arial", 28, "bold")
        ).pack(pady=20)

        reason_list = reason.split(" | ")

        for item in reason_list:
            item = item.strip()

            if "Similar" in item or "Identical" in item or "Copied" in item or "Edited" in item:
                color = "#D00000"
            elif "Cropped" in item or "Missing" in item or "Margin" in item:
                color = "#FFA500"
            elif "Blank" in item:
                color = "#FF6B6B"
            elif "Brightness" in item or "Color" in item or "Lighting" in item:
                color = "#FFD700"
            else:
                color = "#90EE90"

            ctk.CTkLabel(
                popup,
                text=f"• {item}",
                font=("Arial", 15),
                text_color=color,
                anchor="w",
                justify="left",
                wraplength=520
            ).pack(anchor="w", padx=40, pady=6)

        ctk.CTkButton(
            popup,
            text="Close",
            command=popup.destroy
        ).pack(pady=20)

        # =========================================================
        # TEACHER LOGIN PAGE
        # =========================================================

    def show_teacher_login(self):
        self.page_history.append(self.show_home_page)
        
        self.clear_frame()
        
        data = get_courses_batches_sections()

        courses = []
        batches = []
        sections = []

        for item in data:

            if item[0] not in courses:
                courses.append(item[0])

            if item[1] not in batches:
                batches.append(item[1])

            if item[2] not in sections:
                sections.append(item[2])

        login_frame = ctk.CTkFrame(
                self.main_frame,
                width=500,
                height=820,
                fg_color="#1E2433",
                corner_radius=30
            )

        login_frame.place(relx=0.5, rely=0.5, anchor="center")

        login_frame.pack_propagate(False)

        title = ctk.CTkLabel(
                login_frame,
                text="Teacher Login",
                font=("Arial", 35, "bold")
            )

        title.pack(pady=(25, 20))

            # ---------------- NAME ---------------- #

        name_label = ctk.CTkLabel(
                login_frame,
                text="Teacher Name",
                font=("Arial", 18)
            )

        name_label.pack(anchor="w", padx=70)

        self.teacher_name = ctk.CTkEntry(
                login_frame,
                width=350,
                height=50,
                corner_radius=15,
                font=("Arial", 16)
            )

        self.teacher_name.pack(pady=(8, 25))

            # ---------------- PASSWORD ---------------- #

        pass_label = ctk.CTkLabel(
                login_frame,
                text="Password",
                font=("Arial", 18)
            )

        pass_label.pack(anchor="w", padx=70)

        self.teacher_pass = ctk.CTkEntry(
                login_frame,
                width=350,
                height=50,
                corner_radius=15,
                show="*",
                font=("Arial", 16)
            )

        self.teacher_pass.pack(pady=(8, 20))

                    # ---------------- COURSE ---------------- #

        course_label = ctk.CTkLabel(
                login_frame,
                text="Course",
                font=("Arial", 18)
            )

        course_label.pack(anchor="w", padx=70)

        self.teacher_course = ctk.CTkComboBox(
           login_frame,
           values=["Select"] + courses,
           width=350,
           height=50,
           corner_radius=15
)

        self.teacher_course.pack(pady=(8, 15))

            # ---------------- BATCH ---------------- #

        batch_label = ctk.CTkLabel(
                login_frame,
                text="Batch",
                font=("Arial", 18)
            )

        batch_label.pack(anchor="w", padx=70)

        self.teacher_batch = ctk.CTkComboBox(
            login_frame,
            values=["Select"] + batches,
            width=350,
            height=50,
            corner_radius=15
)

        self.teacher_batch.pack(pady=(8, 15))
        
        # ---------------- SECTION ---------------- #

        section_label = ctk.CTkLabel(
            login_frame,
            text="Section",
            font=("Arial", 18)
)

        section_label.pack(anchor="w", padx=70)

        self.teacher_section = ctk.CTkComboBox(
            login_frame,
            values=["Select"] + sections,
            width=350,
            height=50,
            corner_radius=15
)

        self.teacher_section.pack(pady=(8, 20))

            # ---------------- LOGIN BUTTON ---------------- #

        login_btn = ctk.CTkButton(
                login_frame,
                text="Login",
                width=250,
                height=55,
                font=("Arial", 20, "bold"),
                fg_color="#00B4D8",
                hover_color="#0096C7",
                corner_radius=18,
                command=self.teacher_login
            )

        login_btn.pack(pady=(10, 15))

            # ---------------- BACK BUTTON ---------------- #

        back_btn = ctk.CTkButton(
                login_frame,
                text="Back",
                width=120,
                height=40,
                fg_color="#495057",
                hover_color="#343A40",
                command=self.show_home_page
            )
        back_btn.pack(pady=(0, 15))
        
        self.teacher_name.bind(
            "<Return>",
            lambda event: self.teacher_pass.focus()
        )

        self.teacher_pass.bind(
            "<Return>",
            lambda event: self.teacher_login()
)
        # =========================================================
        # TEACHER LOGIN FUNCTION
        # =========================================================

    def teacher_login(self):

        teacher_name = self.teacher_name.get().strip()

        password = self.teacher_pass.get().strip()

        self.logged_course = self.teacher_course.get().strip()

        self.logged_batch = self.teacher_batch.get().strip()

        self.logged_section = self.teacher_section.get().strip()

        # Validation
        if (
            not teacher_name
            or not password
            or self.logged_course == "Select"
            or self.logged_batch == "Select"
            or self.logged_section == "Select"
        ):

            messagebox.showerror(
                "Error",
                "Please fill all fields"
            )

            return

        # Password check
        if password == "admin123":

            self.logged_teacher = teacher_name

            messagebox.showinfo(
                "Success",
                "Teacher Login Successful"
            )

            self.show_teacher_dashboard()

        else:

            messagebox.showerror(
                "Error",
                "Wrong Password"
            )
    
        # =========================================================
        # TEACHER DASHBOARD
        # =========================================================

    def show_teacher_dashboard(self):
            
            self.page_history.append(self.show_teacher_login)
            self.clear_frame()

            self.create_top_navbar("Teacher Dashboard")

            center_frame = ctk.CTkFrame(
                self.main_frame,
                fg_color="transparent"
            )

            center_frame.pack(expand=True)

            dashboard_frame = ctk.CTkFrame(
                center_frame,
                width=900,
                height=350,
                fg_color="#1E2433",
                corner_radius=30
            )

            dashboard_frame.pack()

            dashboard_frame.pack_propagate(False)
            
            task_label = ctk.CTkLabel(
                dashboard_frame,
                text="Select a Task:",
                font=("Arial", 26, "bold"),
                text_color="#C9D1E3"
            )

            task_label.place(
                relx=0.5,
                y=55,
                anchor="center"
            )

            # ---------------- ADD ASSIGNMENT ---------------- #

            add_btn = ctk.CTkButton(
                dashboard_frame,
                text="Add New Assignment",
                width=320,
                height=80,
                font=("Arial", 24, "bold"),
                fg_color="#5E60CE",
                hover_color="#4B4DA8",
                corner_radius=20,
                command=self.show_add_assignment_page
            )
            add_btn.place(x=90, y=120)

            # ---------------- VIEW SUBMISSIONS ---------------- #

            view_btn = ctk.CTkButton(
                dashboard_frame,
                text="View Submitted Assignments",
                width=320,
                height=80,
                font=("Arial", 22, "bold"),
                fg_color="#00B4D8",
                hover_color="#0096C7",
                corner_radius=20,
                command=self.show_submitted_assignments
            )

            view_btn.place(x=490, y=120)
        
            # =========================================================
    # ADD ASSIGNMENT PAGE
    # =========================================================

    def show_add_assignment_page(self):
            
            self.page_history.append(self.show_teacher_dashboard)
            self.clear_frame()

            self.create_top_navbar("Add Assignment")

            main_container = ctk.CTkFrame(
                self.main_frame,
                fg_color="transparent"
            )

            main_container.pack(fill="both", expand=True, padx=30, pady=30)

            # ---------------- LEFT FORM ---------------- #

            form_frame = ctk.CTkFrame(
                main_container,
                width=500,
                height=700,
                fg_color="#1E2433",
                corner_radius=25
            )
            form_frame.pack_propagate(False)
            form_frame.pack(side="left", fill="y", padx=(0, 25))

            form_frame.pack_propagate(False)

            title = ctk.CTkLabel(
                form_frame,
                text="Create Assignment",
                font=("Arial", 30, "bold")
            )

            title.pack(pady=30)

            # ---------------- SUBJECT ---------------- #

            subject_label = ctk.CTkLabel(
                form_frame,
                text="Subject Name",
                font=("Arial", 18)
            )

            subject_label.pack(anchor="w", padx=40)

            self.subject_entry = ctk.CTkEntry(
                form_frame,
                width=380,
                height=45,
                corner_radius=12
            )

            self.subject_entry.pack(pady=(5, 20))

            # ---------------- ASSIGNMENT NAME ---------------- #

            assignment_label = ctk.CTkLabel(
                form_frame,
                text="Assignment Name",
                font=("Arial", 18)
            )

            assignment_label.pack(anchor="w", padx=40)

            self.assignment_entry = ctk.CTkEntry(
                form_frame,
                width=380,
                height=45,
                corner_radius=12
            )

            self.assignment_entry.pack(pady=(5, 20))

            # ---------------- DEADLINE ---------------- #

            deadline_label = ctk.CTkLabel(
                form_frame,
                text="Deadline (DD/MM/YYYY HH:MM)",
                font=("Arial", 18)
            )

            deadline_label.pack(anchor="w", padx=40)

            self.deadline_entry = ctk.CTkEntry(
                form_frame,
                width=380,
                height=45,
                corner_radius=12
            )

            self.deadline_entry.pack(pady=(5, 20))

            # ---------------- TOTAL MARKS ---------------- #

            marks_label = ctk.CTkLabel(
                form_frame,
                text="Total Marks",
                font=("Arial", 18)
            )

            marks_label.pack(anchor="w", padx=40)

            self.marks_entry = ctk.CTkEntry(
                form_frame,
                width=380,
                height=45,
                corner_radius=12
            )

            self.marks_entry.pack(pady=(5, 20))
                # ---------------- ADD BUTTON ---------------- #

            add_btn = ctk.CTkButton(
                form_frame,
                text="Add Assignment",
                width=250,
                height=55,
                font=("Arial", 20, "bold"),
                fg_color="#5E60CE",
                hover_color="#4B4DA8",
                corner_radius=15,
                command=self.save_assignment
            )

            add_btn.pack(pady=20)

            # ---------------- RIGHT PANEL ---------------- #

            right_frame = ctk.CTkFrame(
                main_container,
                fg_color="#1E2433",
                corner_radius=25
            )

            right_frame.pack(side="right", fill="both", expand=True)

            table_title = ctk.CTkLabel(
                right_frame,
                text="Assignments",
                font=("Arial", 30, "bold")
            )

            table_title.pack(pady=30)

            self.assignment_container = ctk.CTkScrollableFrame(
                right_frame,
                width=700,
                height=500,
                fg_color="#2C2F33",
                corner_radius=15
            )

            self.assignment_container.pack(
                
                padx=20,
                pady=20,
                fill="both",
                expand=True
)
            self.load_teacher_assignments()
        # =========================================================
    # VIEW SUBMITTED ASSIGNMENTS
    # =========================================================

    def show_submitted_assignments(self):

        self.page_history.append(self.show_teacher_dashboard)

        self.clear_frame()

        self.create_top_navbar("Submitted Assignments")

        frame = ctk.CTkScrollableFrame(
            self.main_frame,
            fg_color="#1E2433",
            corner_radius=25
        )

        frame.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=30
        )

        title = ctk.CTkLabel(
            frame,
            text="Subjects",
            font=("Arial", 32, "bold")
        )

        title.pack(pady=25)

        assignments = get_teacher_assignments(
            self.logged_teacher,
            self.logged_course,
            self.logged_batch,
            self.logged_section
        )

        shown_subjects = []

        for assignment in assignments:

            subject = assignment[2]

            if subject in shown_subjects:
                continue

            shown_subjects.append(subject)

            subject_btn = ctk.CTkButton(
                frame,
                text=subject,
                width=500,
                height=70,
                font=("Arial", 22, "bold"),
                fg_color="#00B4D8",
                hover_color="#0096C7",
                corner_radius=18,
                command=lambda s=subject:
                self.show_assignment_reviews(s)
            )

            subject_btn.pack(pady=15)
            
            #==========================================================
            # LOAD TEACHER ASSIGNMENTS
            #==========================================================
            
    def load_teacher_assignments(self):

        for widget in self.assignment_container.winfo_children():
          widget.destroy()

        assignments = get_teacher_assignments(
        self.logged_teacher,
        self.logged_course,
        self.logged_batch,
        self.logged_section
    )
        for assignment in assignments:
            
            assignment_id = assignment[0]
            
            subject = assignment[2]
            
            teacher_name = assignment[1]

            assignment_name = assignment[3]

            deadline = assignment[4]

            total_marks = assignment[5]

            assignment_card = ctk.CTkFrame(
                self.assignment_container,
                fg_color="#3A3D46",
                corner_radius=15
            )

            assignment_card.pack(
                fill="x",
                padx=10,
                pady=10
            )

            info_label = ctk.CTkLabel(
                assignment_card,
                text=f"Teacher : {teacher_name}\n\nSubject : {subject}\n\nAssignment : {assignment_name}\n\nDeadline : {deadline}\n\nMarks : {total_marks}",
                justify="left",
                font=("Arial", 16)
            )

            info_label.pack(
                anchor="w",
                padx=20,
                pady=20
            )
            button_frame = ctk.CTkFrame(
                assignment_card,
                fg_color="transparent"
            )

            button_frame.pack(
                anchor="e",
                padx=20,
                pady=(0, 15)
            )
            
            edit_btn = ctk.CTkButton(
                button_frame,
                text="Edit",
                width=100,
                fg_color="#0734C6",
                hover_color="#210EE9",
                command=lambda a=assignment:
                self.edit_assignment(a)
            )

            edit_btn.pack(
                side="left",
                padx=5
            )
            
            delete_btn = ctk.CTkButton(
                button_frame,
                text="Delete",
                width=100,
                fg_color="#D00000",
                hover_color="#9D0208",
                command=lambda a=assignment_id:
                self.delete_assignment(a)
            )

            delete_btn.pack(
                side="left",
                padx=5
            )
  #==========================================================
  # DELETE ASSIGNMENT 
  #==========================================================
            
    def delete_assignment(self, assignment_id):
        
            confirm = messagebox.askyesno(
                "Confirm Delete",
                "Are you sure you want to delete this assignment?"
            )

            if not confirm:
                return
        
            delete_assignment(assignment_id)

            messagebox.showinfo(
                "Deleted",
                "Assignment Deleted Successfully"
            )

            self.load_teacher_assignments()        

# =========================================================
# EDIT ASSIGNMENT
#==========================================================

    def edit_assignment(self, assignment):

        self.subject_entry.delete(0, "end")
        self.assignment_entry.delete(0, "end")
        self.deadline_entry.delete(0, "end")
        self.marks_entry.delete(0, "end")

        self.subject_entry.insert(0, assignment[2])

        self.assignment_entry.insert(0, assignment[3])

        self.deadline_entry.insert(0, assignment[4])

        self.marks_entry.insert(0, assignment[5])

        self.editing_assignment_id = assignment[0]
                
# =========================================================
# SAVE ASSIGNMENT
# =========================================================

    def save_assignment(self):

                subject = self.subject_entry.get().strip()

                assignment_name = self.assignment_entry.get().strip()

                deadline = self.deadline_entry.get().strip()

                total_marks = self.marks_entry.get().strip()

                course = self.logged_course

                batch = self.logged_batch
                
                section = self.logged_section

            # ---------------- VALIDATION ---------------- #

                if (
                    not subject or
                    not assignment_name or
                    not deadline or
                    not total_marks
                
                ):

                    messagebox.showerror(
                        "Error",
                        "All fields are required"
                    )

                    return

                # ---------------- SAVE DATABASE ---------------- #
                
                if hasattr(self, "editing_assignment_id"):

                    update_assignment(
                        self.editing_assignment_id,
                        subject,
                        assignment_name,
                        deadline,
                        int(total_marks)
                    )

                    del self.editing_assignment_id

                    self.load_teacher_assignments()

                    messagebox.showinfo(
                        "Success",
                        "Assignment Updated Successfully"
                    )

                    return
                                
                add_assignment( self.logged_teacher,
                    subject,
                    assignment_name,
                    deadline,
                    int(total_marks),
                    course,
                    batch,
                    section
                )
                self.load_teacher_assignments()
                
                self.subject_entry.delete(0, "end")

                self.assignment_entry.delete(0, "end")

                self.deadline_entry.delete(0, "end")

                self.marks_entry.delete(0, "end")
                
                # ---------------- SUCCESS ---------------- #

                messagebox.showinfo(
                    "Success",
                    "Assignment Added Successfully"
                )
                