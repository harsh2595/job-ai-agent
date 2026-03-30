import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication
import os

EMAIL = "harshkashyap.hk996@gmail.com"
APP_PASSWORD = "ixpjnlpkottuozml"

FIXED_BODY = """
Dear Hiring Manager,

I hope this email finds you well. My name is Harsh Kashyap, and I am writing to express my interest in DevOps Engineer opportunities at your company.

I have hands-on experience working with AWS, Terraform, Docker, Kubernetes, Jenkins, and GitHub Actions. I have worked on building CI/CD pipelines, deploying containerized applications, and managing cloud infrastructure. I am passionate about improving deployment workflows, automation, and system reliability.

I would greatly appreciate the opportunity to contribute my skills and learn from your team.

Thank you for your time and consideration.

Best regards,
Harsh Kashyap
Phone: +91 9045347984
Email: harshkashyap.hk996@gmail.com
LinkedIn: https://www.linkedin.com/in/harsh-kashyap-099213213/
GitHub: https://github.com/harsh2595
"""

def send_email(to_email, body, resume_path):

    msg = MIMEMultipart()
    msg["Subject"] = "Application for Junior Devops Engineer Role"
    msg["From"] = EMAIL
    msg["To"] = to_email

    # Use fixed email body
    msg.attach(MIMEText(FIXED_BODY, "plain"))

    # -------- Resume Attachment --------
    if resume_path and os.path.exists(resume_path):
        with open(resume_path, "rb") as f:
            part = MIMEApplication(f.read(), _subtype="pdf")

        part.add_header(
            "Content-Disposition",
            "attachment",
            filename=os.path.basename(resume_path)
        )

        msg.attach(part)
    else:
        print("Resume not found:", resume_path)

    # -------- Cover Letter Attachment --------
    cover_letter = "cover_letter.txt"

    if os.path.exists(cover_letter):
        with open(cover_letter, "rb") as f:
            part = MIMEApplication(f.read(), _subtype="txt")

        part.add_header(
            "Content-Disposition",
            "attachment",
            filename="cover_letter.txt"
        )

        msg.attach(part)
    else:
        print("Cover letter not found")

    # -------- Send Email --------
    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(EMAIL, APP_PASSWORD)
        server.sendmail(EMAIL, to_email, msg.as_string())
        server.quit()

        print("Email sent to", to_email)

    except Exception as e:
        print("Failed to send email:", e)
