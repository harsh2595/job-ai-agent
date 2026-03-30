# modules/resume_generator.py
import subprocess
import os
from fpdf import FPDF

def generate_resume(company, job_description):
    # Read base resume text
    base_resume_path = "resume/base_resume.txt"
    if not os.path.exists(base_resume_path):
        raise FileNotFoundError(f"{base_resume_path} not found. Please create it.")

    with open(base_resume_path) as f:
        base_resume = f.read()

    prompt = f"""
Customize this DevOps resume for the following job:

Company: {company}
Job Description:
{job_description}

Resume:
{base_resume}

Return a complete, optimized resume text.
"""

    result = subprocess.run(
        ["ollama", "run", "qwen2.5:1.5b", prompt],
        capture_output=True,
        text=True
    )

    new_resume = result.stdout.strip()

    os.makedirs("resume/generated", exist_ok=True)
    filename = f"resume/generated/{company.lower().replace(' ','_')}_resume.pdf"

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=11)

    for line in new_resume.split("\n"):
        pdf.cell(0, 8, txt=line, ln=True)

    pdf.output(filename)

    return filename
