# modules/ai_writer.py
import subprocess

# -------- Candidate Info --------
CANDIDATE_NAME = "Harsh Kashyap"
EMAIL = "harshkashyap.hk996@gmail.com"
PHONE = "+91 9045347984"
GITHUB = "https://github.com/harsh2595"
LINKEDIN = "https://www.linkedin.com/in/harsh-kashyap-099213213/"

def generate_email(company):
    prompt = f"""
Write a professional cold email for a DevOps Engineer application.

Candidate:
{CANDIDATE_NAME}
Skills: AWS, Terraform, Docker, Kubernetes, Jenkins, GitHub Actions

Company:
{company}
Requirements:
Do NOT include placeholders like [Company Name], [Company Website], [Your Email], etc.
Keep email concise, professional, friendly.
End with a single signature including full contact info.
Return only the final email body.
Keep the email short, professional, and polite.
Do NOT include a subject line.
Use Best Regards once at the bottom
Do NOT include personal contact info — we will add it automatically.
"""

    result = subprocess.run(
        ["ollama", "run", "qwen2.5:3b", prompt],
        capture_output=True,
        text=True
    )

    email_text = result.stdout.strip()

    # Remove any "Subject:" line if Ollama added it
    lines = [line for line in email_text.split("\n") if not line.lower().startswith("subject:")]
    email_text = "\n".join(lines).strip()

    # Force add contact info at the bottom
    contact_info = f"\n\nBest regards,\n\n{CANDIDATE_NAME}\nEmail: {EMAIL}\nPhone: {PHONE}\nGitHub: {GITHUB}\nLinkedIn: {LINKEDIN}"
    email_text += contact_info

    return email_text
