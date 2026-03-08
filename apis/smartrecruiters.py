import requests
from utils.filters import role_match, location_match

def fetch_smartrecruiters(companies, keywords, locations):

    jobs_data = []

    for company in companies:

        company = company.strip()

        print("\nChecking SmartRecruiters:", company)

        total_jobs = 0
        role_filtered = 0
        location_filtered = 0
        accepted = 0

        url = f"https://api.smartrecruiters.com/v1/companies/{company}/postings"

        try:

            response = requests.get(url, timeout=10)

            if response.status_code != 200:
                print("API request failed:", response.status_code)
                continue

            data = response.json()

            jobs = data.get("content", [])

            total_jobs = len(jobs)

            for job in jobs:

                title = job.get("name", "").lower()

                location = job.get("location", {})
                location = location.get("city", "").lower()

                if not role_match(title, keywords):
                    role_filtered += 1
                    continue

                if not location_match(location, locations):
                    location_filtered += 1
                    continue

                accepted += 1

                jobs_data.append({
                    "Company": company,
                    "Title": job.get("name", ""),
                    "Location": job.get("location", {}).get("city", ""),
                    "Platform": "SmartRecruiters",
                    "Link": job.get("ref", "")
                })

            print(
                f"Total: {total_jobs} | Role filtered: {role_filtered} | "
                f"Location filtered: {location_filtered} | Accepted: {accepted}"
            )

        except Exception as e:
            print("Error:", company, e)

    return jobs_data