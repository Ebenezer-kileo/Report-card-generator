# report_card_app.py

from fpdf import FPDF
import tkinter as tk
from tkinter import messagebox
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication
from email.mime.text import MIMEText

# -----------------------------------------
# ORIGINAL PDF CLASS (unchanged)
# -----------------------------------------
class PDF(FPDF):
    def header(self):
        self.image('sharda1logo.jpeg', 100, 8, 25)
        self.set_font('arial', 'BU', 30)
        self.cell(30)
        self.cell(0, 40, 'Sharda University.', ln=True, border=0, align='C')
        self.ln(20)

    def footer(self):
        self.set_y(-15)
        self.set_font('helvetica', 'I', 10)
        self.cell(0, 10, f'page {self.page_no()}', align='C')

    def add_section(self, required, data):
        self.set_font('arial', 'B', 20)
        self.cell(80, 10, required, border=1)
        self.set_font('arial', '', 17)
        self.cell(50, 10, str(data), ln=1, border=1)

# -----------------------------------------
# Email Sending Function
# -----------------------------------------
def send_email(sender_email, sender_password, receiver_email, filename):
    try:
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = receiver_email
        msg['Subject'] = 'Your Report Card - Sharda University'
        msg.attach(MIMEText("Please find your report card attached.", 'plain'))

        with open(filename, 'rb') as file:
            part = MIMEApplication(file.read(), Name='me.pdf')
            part['Content-Disposition'] = 'attachment; filename="me.pdf"'
            msg.attach(part)

        with smtplib.SMTP('smtp.gmail.com', 587) as server:
            server.starttls()
            server.login(sender_email, sender_password)
            server.send_message(msg)

        messagebox.showinfo("Success", "Email sent successfully!")

    except Exception as e:
        messagebox.showerror("Error", f"Failed to send email:\n{e}")

# -----------------------------------------
# Generate PDF + Optional Email
# -----------------------------------------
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
        sender_email = entry_email.get()
        sender_password = entry_password.get()
        receiver_email = entry_receiver.get()

        pdf = PDF('P', 'mm', 'A4')
        pdf.set_auto_page_break(auto=True, margin=15)
        pdf.add_page()
        pdf.add_section('Name:', name)
        pdf.add_section('University:', university)
        pdf.add_section('Program:', program)
        pdf.add_section('Section:', section)
        pdf.add_section('Semester:', semester)
        pdf.add_section('Mathematics:', math)
        pdf.add_section('Electronics:', electronics)
        pdf.add_section('C language:', c_prog)
        pdf.add_section('Data Structures:', dsa)
        pdf.add_section('Internet of Things:', iot)

        filename = 'me.pdf'
        pdf.output(filename)

        messagebox.showinfo("PDF Generated", "PDF generated successfully!")

        # Send email if email fields are filled
        if sender_email and sender_password and receiver_email:
            send_email(sender_email, sender_password, receiver_email, filename)

    except Exception as e:
        messagebox.showerror("Error", f"Something went wrong:\n{e}")

# -----------------------------------------
# GUI Setup
# -----------------------------------------
root = tk.Tk()
root.title("Report Card Generator")
root.configure(bg="#1e1e1e")
root.geometry("600x700")

def create_label(text, row):
    label = tk.Label(root, text=text, bg="#1e1e1e", fg="#ffffff", font=("Arial", 12))
    label.grid(row=row, column=0, sticky='w', padx=20, pady=5)

def create_entry(row):
    entry = tk.Entry(root, width=40, bg="#2e2e2e", fg="white", insertbackground='white')
    entry.grid(row=row, column=1, padx=10)
    return entry

# Form Fields
fields = [
    "Name", "University", "Program", "Section", "Semester",
    "Mathematics Score", "Electronics Score", "C Programming Score", "DSA Score", "IoT Score",
    "Sender Email", "Sender Password", "Receiver Email"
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

# Button
submit_btn = tk.Button(root, text="Generate PDF & Send Email", command=generate_pdf_and_email,
                       bg="#444", fg="white", font=("Arial", 12))
submit_btn.grid(row=len(fields), column=0, columnspan=2, pady=20)

# Start GUI
root.mainloop()
