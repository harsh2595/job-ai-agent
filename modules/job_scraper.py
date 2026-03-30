import requests
import pandas as pd
from bs4 import BeautifulSoup
import time

# ---------------- CONFIG ----------------

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

OUTPUT_FILE = "data/devops_jobs.csv"

# ---------------- FILTERS ----------------

JUNIOR_KEYWORDS = [
    "junior", "associate", "intern", "internship",
    "trainee", "entry level", "fresher",
    "0 year", "1 year", "2 year",
    "0-1", "0-2"
]

SENIOR_KEYWORDS = [
    "senior", "lead", "staff",
    "principal", "manager", "director", "head"
]


def is_junior_role(title: str) -> bool:
    title = title.lower()

    if "devops" not in title:
        return False

    if any(bad in title for bad in SENIOR_KEYWORDS):
        return False

    if any(good in title for good in JUNIOR_KEYWORDS):
        return True

    return False


# ---------------- UTILS ----------------

def safe_request(url):
    try:
        r = requests.get(url, headers=HEADERS, timeout=10)
        if r.status_code == 200:
            return r
    except Exception as e:
        print(f"❌ Request failed: {url}")
    return None


def add_job(jobs, company, title, link, source):
    if not title:
        return

    if is_junior_role(title):
        jobs.append({
            "company": company.strip() if company else "Unknown",
            "title": title.strip(),
            "link": link,
            "source": source
        })


# ---------------- SCRAPERS ----------------

def scrape_remoteok(jobs):
    print("🔎 RemoteOK")
    r = safe_request("https://remoteok.com/api")
    if not r:
        return

    for job in r.json():
        if isinstance(job, dict):
            add_job(
                jobs,
                job.get("company"),
                job.get("position"),
                job.get("url"),
                "RemoteOK"
            )


def scrape_remotive(jobs):
    print("🔎 Remotive")
    r = safe_request("https://remotive.com/api/remote-jobs")
    if not r:
        return

    for job in r.json().get("jobs", []):
        add_job(
            jobs,
            job.get("company_name"),
            job.get("title"),
            job.get("url"),
            "Remotive"
        )


def scrape_workingnomads(jobs):
    print("🔎 WorkingNomads")
    r = safe_request("https://www.workingnomads.com/jobsapi/job/_search?query=devops")
    if not r:
        return

    for job in r.json():
        add_job(
            jobs,
            job.get("company_name"),
            job.get("title"),
            job.get("url"),
            "WorkingNomads"
        )


def scrape_jobspresso(jobs):
    print("🔎 Jobspresso")
    r = safe_request("https://jobspresso.co/remote-devops-jobs/")
    if not r:
        return

    soup = BeautifulSoup(r.text, "html.parser")

    for job in soup.select("article"):
        text = job.get_text(" ", strip=True)
        add_job(jobs, "Unknown", text, "https://jobspresso.co", "Jobspresso")


def scrape_internshala(jobs):
    print("🔎 Internshala")
    r = safe_request("https://internshala.com/internships/devops-internship")
    if not r:
        return

    soup = BeautifulSoup(r.text, "html.parser")

    for job in soup.select(".individual_internship"):
        title = job.get_text(" ", strip=True)
        add_job(jobs, "Various", title, "https://internshala.com", "Internshala")


def scrape_eu_remote(jobs):
    print("🔎 EU Remote Jobs")
    r = safe_request("https://euremotejobs.com/remote-devops-jobs/")
    if not r:
        return

    soup = BeautifulSoup(r.text, "html.parser")

    for job in soup.select("article"):
        text = job.get_text(" ", strip=True)
        add_job(jobs, "Unknown", text, "https://euremotejobs.com", "EU Remote")


def scrape_yc_jobs(jobs):
    print("🔎 YCombinator Jobs")
    r = safe_request("https://www.ycombinator.com/jobs")
    if not r:
        return

    soup = BeautifulSoup(r.text, "html.parser")

    for job in soup.select("a"):
        text = job.get_text(strip=True)
        add_job(jobs, "YC Startup", text, "https://www.ycombinator.com/jobs", "YC")

def scrape_naukri(jobs):
    print("🔎 Naukri")
    r = safe_request("https://www.naukri.com/devops-engineer-jobs")
    if not r:
        return

    soup = BeautifulSoup(r.text, "html.parser")

    for job in soup.select("article"):
        text = job.get_text(" ", strip=True)
        add_job(jobs, "Naukri", text, "https://www.naukri.com", "Naukri")        

def scrape_indeed(jobs):
    print("🔎 Indeed")
    r = safe_request("https://in.indeed.com/jobs?q=devops+intern")
    if not r:
        return

    soup = BeautifulSoup(r.text, "html.parser")

    for job in soup.select("a"):
        text = job.get_text(" ", strip=True)
        add_job(jobs, "Indeed", text, "https://in.indeed.com", "Indeed")

def scrape_instahyre(jobs):
    print("🔎 Instahyre")
    r = safe_request("https://www.instahyre.com/jobs/devops-engineer/")
    if not r:
        return

    soup = BeautifulSoup(r.text, "html.parser")

    for job in soup.select("div"):
        text = job.get_text(" ", strip=True)
        add_job(jobs, "Instahyre", text, "https://www.instahyre.com", "Instahyre")

def scrape_hirist(jobs):
    print("🔎 Hirist")
    r = safe_request("https://www.hirist.tech/search/devops")
    if not r:
        return

    soup = BeautifulSoup(r.text, "html.parser")

    for job in soup.select("div"):
        text = job.get_text(" ", strip=True)
        add_job(jobs, "Hirist", text, "https://www.hirist.tech", "Hirist")

def scrape_foundit(jobs):  # Monster India rebrand
    print("🔎 Foundit")
    r = safe_request("https://www.foundit.in/srp/results?query=devops")
    if not r:
        return

    soup = BeautifulSoup(r.text, "html.parser")

    for job in soup.select("div"):
        text = job.get_text(" ", strip=True)
        add_job(jobs, "Foundit", text, "https://www.foundit.in", "Foundit")

def scrape_timesjobs(jobs):
    print("🔎 TimesJobs")
    r = safe_request("https://www.timesjobs.com/candidate/job-search.html?searchType=personalizedSearch&txtKeywords=devops")
    if not r:
        return

    soup = BeautifulSoup(r.text, "html.parser")

    for job in soup.select("li"):
        text = job.get_text(" ", strip=True)
        add_job(jobs, "TimesJobs", text, "https://www.timesjobs.com", "TimesJobs")

def scrape_freshersworld(jobs):
    print("🔎 Freshersworld")
    r = safe_request("https://www.freshersworld.com/jobs/category/devops-jobs")
    if not r:
        return

    soup = BeautifulSoup(r.text, "html.parser")

    for job in soup.select("div"):
        text = job.get_text(" ", strip=True)
        add_job(jobs, "Freshersworld", text, "https://www.freshersworld.com", "Freshersworld")

def scrape_cutshort(jobs):
    print("🔎 Cutshort")
    r = safe_request("https://cutshort.io/jobs/devops-jobs")
    if not r:
        return

    soup = BeautifulSoup(r.text, "html.parser")

    for job in soup.select("a"):
        text = job.get_text(" ", strip=True)
        add_job(jobs, "Cutshort", text, "https://cutshort.io", "Cutshort")

        

# ---------------- MAIN ----------------

def scrape_all_jobs():

    jobs = []

    scrape_remoteok(jobs)
    time.sleep(1)

    scrape_remotive(jobs)
    time.sleep(1)

    scrape_workingnomads(jobs)
    time.sleep(1)

    scrape_jobspresso(jobs)
    time.sleep(1)

    scrape_internshala(jobs)
    time.sleep(1)

    scrape_eu_remote(jobs)
    time.sleep(1)

    scrape_yc_jobs(jobs)

    # -------- CLEAN --------

    df = pd.DataFrame(jobs)

    if df.empty:
        print("❌ No jobs found")
        return

    df.drop_duplicates(subset=["title", "company"], inplace=True)

    df.to_csv(OUTPUT_FILE, index=False)

    print(f"\n✅ Total Jobs Found: {len(df)}")
    print(f"📁 Saved to: {OUTPUT_FILE}")


# ---------------- RUN ----------------

if __name__ == "__main__":
    scrape_all_jobs()

def scrape_jobs():
    jobs = []

    scrape_yc_jobs(jobs)
    scrape_naukri(jobs)
    scrape_indeed(jobs)
    scrape_instahyre(jobs)
    scrape_hirist(jobs)
    scrape_foundit(jobs)
    scrape_timesjobs(jobs)
    scrape_freshersworld(jobs)
    scrape_cutshort(jobs)

    return jobs