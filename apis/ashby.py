import requests
from utils.filters import role_match, location_match

def fetch_ashby(companies, keywords, locations):

    jobs_data = []

    for company in companies:

        company = company.lower().strip()

        print("\nChecking Ashby:", company)

        total_jobs = 0
        role_filtered = 0
        location_filtered = 0
        accepted = 0

        url = f"https://jobs.ashbyhq.com/api/non-user-graphql?company={company}"

        payload = {
            "query": """
            query {
              jobBoard {
                jobs {
                  id
                  title
                  locationName
                  jobUrl
                }
              }
            }
            """
        }

        headers = {
            "Content-Type": "application/json"
        }

        try:

            response = requests.post(
                url,
                json=payload,
                headers=headers,
                timeout=10
            )

            if response.status_code != 200:
                print("API request failed")
                continue

            data = response.json()

            jobs = data.get("data", {}).get("jobBoard", {}).get("jobs", [])

            total_jobs = len(jobs)

            for job in jobs:

                title = job.get("title", "").lower()
                location = job.get("locationName", "").lower()

                if not role_match(title, keywords):
                    role_filtered += 1
                    continue

                if not location_match(location, locations):
                    location_filtered += 1
                    continue

                accepted += 1

                jobs_data.append({
                    "Company": company,
                    "Title": job.get("title", ""),
                    "Location": job.get("locationName", ""),
                    "Platform": "Ashby",
                    "Link": job.get("jobUrl", "")
                })

            print(
                f"Total: {total_jobs} | Role filtered: {role_filtered} | "
                f"Location filtered: {location_filtered} | Accepted: {accepted}"
            )

        except Exception as e:
            print("Error:", company, e)

    return jobs_data