import pandas as pd
import os

from modules.job_scraper import scrape_jobs
from modules.email_finder import find_emails
from modules.email_sender import send_email

# -------- Config --------
APPLIED_FILE = "data/applied_jobs.csv"
RESUME_PATH = "resume/resume.pdf"
MANUAL_EMAIL_FILE = "data/manual_emails.csv"
os.makedirs("data", exist_ok=True)


# -------- Email Template --------
def generate_email(company):
    return f"""
Subject: Application for DevOps Engineer Role

Hi,

I hope you are doing well.

I am reaching out to express my interest in opportunities at {company}. I have experience in AWS, Terraform, Docker, Kubernetes, and CI/CD pipelines.

I have worked on building scalable infrastructure and automating deployments using modern DevOps practices.

I have attached my resume for your consideration.

Looking forward to hearing from you.

Best regards,  
Harsh Kashyap
"""


# -------- Helper Functions --------
def load_applied_jobs():
    try:
        df = pd.read_csv(APPLIED_FILE, names=["company"])
        return set(df["company"].str.strip().str.lower())
    except FileNotFoundError:
        return set()


def save_applied_job(company):
    df = pd.DataFrame([{"company": company.strip()}])
    df.to_csv(APPLIED_FILE, mode="a", header=False, index=False)


def load_manual_emails():
    if not os.path.exists(MANUAL_EMAIL_FILE):
        return []
    df = pd.read_csv(MANUAL_EMAIL_FILE)
    leads = []
    for _, row in df.iterrows():
        company = str(row.get("company", "")).strip()
        email = str(row.get("email", "")).strip()
        if company and email:
            leads.append((company, email))
    return leads


# -------- Main Function --------
def run():
    applied_companies = load_applied_jobs()
    print("Previously applied:", len(applied_companies))

    # -------- Step 1: Manual Emails --------
    manual_leads = load_manual_emails()
    if manual_leads:
        print("Applying to manual email list...")
        for company, email in manual_leads:
            company_key = company.strip().lower()
            if company_key in applied_companies:
                print("Skipping already applied (manual):", company)
                continue

            print("Applying to (manual):", company)
            body = generate_email(company)
            send_email(email, body, RESUME_PATH)
            save_applied_job(company)
            applied_companies.add(company_key)
    else:
        print("No manual emails found.")

    # -------- Step 2: Auto Scrape --------
    print("Scraping jobs from all configured portals...")
    scrape_jobs()
    print("Finding recruiter emails from scraped data...")
    auto_leads = find_emails()

    if not auto_leads:
        print("No scraped leads found. Done.")
        return

    for company, email in auto_leads:
        company_key = company.strip().lower()
        if company_key in applied_companies:
            print("Skipping already applied (scraper):", company)
            continue

        print("Applying to (scraper):", company)
        body = generate_email(company)
        send_email(email, body, RESUME_PATH)
        save_applied_job(company)
        applied_companies.add(company_key)

    print("All applications processed.")


if __name__ == "__main__":
    run()

import pandas as pd

jobs = scrape_jobs()

df = pd.DataFrame(jobs)
df.drop_duplicates(inplace=True)
df.to_csv("data/jobs.csv", index=False)

print("Saved", len(df), "jobs")