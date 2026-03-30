import pandas as pd
import os

COMPANIES_FILE = "data/companies.csv"

def find_emails():
    if not os.path.exists(COMPANIES_FILE):
        print("companies.csv not found")
        return []

    df = pd.read_csv(COMPANIES_FILE)
    leads = []

    for _, row in df.iterrows():
        company = str(row.get("company")).strip()
        if company:
            # Simple email generation: hr@company.com
            email = f"hr@{company.lower().replace(' ', '')}.com"
            leads.append((company, email))

    print("Emails generated:", len(leads))
    return leads
