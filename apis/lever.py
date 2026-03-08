import requests
from utils.filters import role_match, location_match

def fetch_lever(companies, keywords, locations):

    jobs_data = []

    for company in companies:

        company = company.lower().strip()

        print("\nChecking Lever:", company)

        total_jobs = 0
        role_filtered = 0
        location_filtered = 0
        accepted = 0

        url = f"https://api.lever.co/v0/postings/{company}"

        try:

            response = requests.get(url, timeout=10)

            if response.status_code != 200:
                print("API request failed:", response.status_code)
                continue

            jobs = response.json()

            if not isinstance(jobs, list):
                print("Unexpected response format")
                continue

            total_jobs = len(jobs)

            for job in jobs:

                title = job.get("text", "").lower()
                location = job.get("categories", {}).get("location", "").lower()

                if not role_match(title, keywords):
                    role_filtered += 1
                    continue

                if not location_match(location, locations):
                    location_filtered += 1
                    continue

                accepted += 1

                jobs_data.append({
                    "Company": company,
                    "Title": job.get("text", ""),
                    "Location": job.get("categories", {}).get("location", ""),
                    "Platform": "Lever",
                    "Link": job.get("hostedUrl", "")
                })

            print(
                f"Total: {total_jobs} | Role filtered: {role_filtered} | "
                f"Location filtered: {location_filtered} | Accepted: {accepted}"
            )

        except Exception as e:
            print("Error:", company, e)

    return jobs_data