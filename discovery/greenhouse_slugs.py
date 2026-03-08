import requests
import json
import time
from pathlib import Path


def update_greenhouse():

    CONFIG_FILE = Path(__file__).resolve().parent.parent / "config.json"

    candidates = [
        "stripe",
        "databricks",
        "coinbase",
        "airbnb",
        "instacart",
        "reddit",
        "brex",
        "plaid",
        "affirm",
        "coursera",
        "elastic",
        "docker",
        "unity",
        "rippling",
        "zapier",
        "hashicorp",
        "segment",
        "asana",
        "notion",
        "scaleai",
        "snowflake",
        "shopify",
        "dropbox",
        "lyft",
        "robinhood",
        "doordash",
        "openai",
        "figma",
        "datadog",
        "twilio"
    ]

    # load existing config
    with open(CONFIG_FILE) as f:
        config = json.load(f)

    existing = set(config.get("greenhouse_companies", []))

    new_valid = []

    for slug in candidates:

        url = f"https://boards-api.greenhouse.io/v1/boards/{slug}/jobs"

        try:
            r = requests.get(url, timeout=10)

            if r.status_code != 200:
                continue

            data = r.json()

            if "jobs" in data:

                if slug not in existing:
                    print("New valid board:", slug)
                    new_valid.append(slug)

        except:
            pass

        time.sleep(0.3)

    config["greenhouse_companies"] = sorted(
        list(existing.union(new_valid))
    )

    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=2)

    #print("\nAdded", len(new_valid), "new companies")
    #print("Total greenhouse companies:", len(config["greenhouse_companies"]))