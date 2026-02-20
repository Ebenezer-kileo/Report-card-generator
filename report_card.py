from fpdf import FPDF
import tkinter as tk
from tkinter import messagebox
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication
from email.mime.text import MIMEText

# GPA calculation based on marks (out of 10)
def calculate_gpa(mark):
    if mark > 100:
        return "invalid input"
    elif mark >= 90:
        return 10, "Excellent"
    elif mark >= 80:
        return 9, "Very Good"
    elif mark >= 70:
        return 8, "Good"
    elif mark >= 60:
        return 7, "Fair"
    elif mark >= 50:
        return 6, "Pass"
    else:
        return 4, "Needs Improvement"

class PDF(FPDF):
    def header(self):
        self.image('sharda1logo.jpeg', 100, 8, 25)
        self.set_font('helvetica', 'BU', 20)
        self.cell(0, 40, 'Sharda University', ln=True, border=0, align='C')
        self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font('helvetica', 'I', 10)
        self.cell(0, 10, f'Page {self.page_no()}', align='C')

    def add_section(self, title, data):
        self.set_font('helvetica', 'B', 14)
        self.cell(50, 10, title, border=1)
        self.set_font('helvetica', '', 12)
        self.cell(0, 10, str(data), border=1, ln=True)

def send_email(sender_email, sender_password, receiver_email, filename):
    try:
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = receiver_email
        msg['Subject'] = 'Your Report Card - Sharda University'

        msg.attach(MIMEText("Please find your report card attached.", 'plain'))

        with open(filename, 'rb') as file:
            part = MIMEApplication(file.read(), Name='report.pdf')
            part['Content-Disposition'] = 'attachment; filename="report.pdf"'
            msg.attach(part)

        with smtplib.SMTP('smtp.gmail.com', 587) as server:
            server.starttls()
            server.login(sender_email, sender_password)
            server.send_message(msg)

        messagebox.showinfo("Success", "Email sent successfully!")

    except Exception as e:
        messagebox.showerror("Error", f"Failed to send email:\n{e}")

def generate_pdf_and_email():
    try:
        name = entry_name.get()
        university = entry_university.get()
        program = entry_program.get()
        section = entry_section.get()
        semester = entry_semester.get()
        math = int(entry_math.get())
        electronics = int(entry_electronics.get())
        c_prog = int(entry_cprog.get())
        dsa = int(entry_dsa.get())
        iot = int(entry_iot.get())

        # Calculate GPA for each subject
        subjects = {
            "Mathematics": math,
            "Electronics": electronics,
            "C Programming": c_prog,
            "Data Structures": dsa,
            "IoT": iot
        }

        total_gpa = 0
        remarks = []

        for sub, mark in subjects.items():
            gpa, remark = calculate_gpa(mark)
            total_gpa += gpa
            remarks.append((sub, mark, gpa, remark))

        final_gpa = round(total_gpa / len(subjects), 2)

        # Create PDF
        pdf = PDF('P', 'mm', 'A4')
        pdf.set_auto_page_break(auto=True, margin=15)
        pdf.add_page()

        pdf.add_section('Name:', name)
        pdf.add_section('University:', university)
        pdf.add_section('Program:', program)
        pdf.add_section('Section:', section)
        pdf.add_section('Semester:', semester)

        for sub, mark, gpa, remark in remarks:
            pdf.add_section(f'{sub}:', f'{mark} | GPA: {gpa} | {remark}')

        pdf.add_section('Final GPA:', final_gpa)

        # Remark based on final GPA
        if final_gpa >= 9:
            final_remark = "Excellent Performance!"
        elif final_gpa >= 8:
            final_remark = "Very Good Performance"
        elif final_gpa >= 7:
            final_remark = "Good Performance"
        elif final_gpa >= 6:
            final_remark = "Satisfactory"
        else:
            final_remark = "Needs Improvement"

        pdf.add_section('Remark:', final_remark)
        pdf.ln(30)  # add vertical space before signatures
        pdf.set_font('helvetica', 'B', 12)

        # Mentor's Signature 
        pdf.cell(90, 10, "Mentor's Signature:", border=0, align='L')

        # Department Leader's Signature 
        pdf.cell(90, 10, "Department Leader's Signature:", border=0, align='R')

        pdf.ln(20)  # some space for signatures

        filename = 'report.pdf'
        pdf.output(filename)

        messagebox.showinfo("PDF Generated", "PDF generated successfully!")

        if entry_email.get() and entry_password.get():
            send_email(entry_email.get(), entry_password.get(), entry_receiver.get(), filename)

    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numbers for scores.")
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred:\n{e}")

# --- GUI Setup ---
root = tk.Tk()
root.title("Report Card Generator - Sharda")
root.configure(bg="#1e1e1e")
root.geometry("600x800")

def create_label(text, row):
    label = tk.Label(root, text=text, bg="#1e1e1e", fg="#ffffff", font=("Arial", 12))
    label.grid(row=row, column=0, sticky='w', padx=20, pady=5)

def create_entry(row):
    entry = tk.Entry(root, width=40, bg="#2e2e2e", fg="white", insertbackground='white')
    entry.grid(row=row, column=1, padx=10)
    return entry

fields = [
    "Name", "University", "Program", "Section", "Semester",
    "Mathematics Score", "Electronics Score", "C Programming Score", "DSA Score", "IoT Score",
    "Sender Email", "Sender Password (Use App Password)", "Receiver Email"
]

entries = []
for idx, field in enumerate(fields):
    create_label(field + ":", idx)
    entries.append(create_entry(idx))

(
    entry_name, entry_university, entry_program, entry_section, entry_semester,
    entry_math, entry_electronics, entry_cprog, entry_dsa, entry_iot,
    entry_email, entry_password, entry_receiver
) = entries
entry_password.config(show="*")

submit_btn = tk.Button(root, text="Generate PDF & Send Email", command=generate_pdf_and_email, bg="#444", fg="white", font=("calibri", 12))
submit_btn.grid(row=len(fields), column=0, columnspan=2, pady=20)

root.mainloop()

