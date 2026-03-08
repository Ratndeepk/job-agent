import json
import pandas as pd
import os
from datetime import datetime

from apis.greenhouse import fetch_greenhouse
from apis.lever import fetch_lever
from apis.smartrecruiters import fetch_smartrecruiters
from apis.ashby import fetch_ashby

# discovery scripts
from discovery.greenhouse_slugs import update_greenhouse
from discovery.lever_slugs import update_lever
from discovery.ashby_slugs import update_ashby
from discovery.smartrecruiters_slug import update_smartrecruiters

from utils.database import init_db, save_jobs

init_db() # initialize database

# -------------------------
# ASK USER FOR DISCOVERY
# -------------------------

choice = input("Run company discovery before crawling? (y/n): ").strip().lower()

if choice == "y":

    print("\nRunning discovery...\n")

    update_greenhouse()
    update_lever()
    update_ashby()
    update_smartrecruiters()

    print("\nDiscovery completed\n")


# -------------------------
# LOAD CONFIG
# -------------------------

with open("config.json") as f:
    config = json.load(f)

keywords = config["keywords"]
locations = config["locations"]

greenhouse_companies = config["greenhouse_companies"]
lever_companies = config["lever_companies"]
smartrecruiters_companies = config["smartrecruiters_companies"]
ashby_companies = config["ashby_companies"]

jobs_data = []

# -------------------------
# RUN CRAWLERS
# -------------------------

jobs_data += fetch_greenhouse(greenhouse_companies, keywords, locations)
jobs_data += fetch_lever(lever_companies, keywords, locations)
jobs_data += fetch_smartrecruiters(smartrecruiters_companies, keywords, locations)
jobs_data += fetch_ashby(ashby_companies, keywords, locations)


# -------------------------
# SAVE RESULTS
# -------------------------

df = pd.DataFrame(jobs_data)

df = df.drop_duplicates(subset=["Company", "Title", "Location"])

desktop = os.path.join(os.path.expanduser("~"), "Desktop")
job_agent_folder = os.path.join(desktop, "job agent")

output_folder = os.path.join(job_agent_folder, "output")

os.makedirs(output_folder, exist_ok=True)

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

file_name = f"data_engineer_jobs_{timestamp}.xlsx"

file_path = os.path.join(output_folder, file_name)

df.to_excel(file_path, index=False)
save_jobs(jobs_data)
print("\nSaved:", file_path)
print("Total jobs found:", len(df))