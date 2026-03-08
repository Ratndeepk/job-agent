import requests
import json
import time
from pathlib import Path


def update_ashby():

    CONFIG_FILE = Path(__file__).resolve().parent.parent / "config.json"

    candidates = [
        "openai",
        "notion",
        "ramp",
        "scaleai",
        "retool",
        "cursor",
        "modal",
        "perplexity",
        "runway",
        "anthropic"
    ]

    with open(CONFIG_FILE) as f:
        config = json.load(f)

    existing = set(config.get("ashby_companies", []))

    new_valid = []

    for slug in candidates:

        url = f"https://jobs.ashbyhq.com/api/non-user-graphql?company={slug}"

        payload = {
            "query": """
            query {
              jobBoard {
                jobs {
                  id
                }
              }
            }
            """
        }

        try:

            r = requests.post(url, json=payload)

            if r.status_code != 200:
                continue

            data = r.json()

            jobs = data.get("data", {}).get("jobBoard", {}).get("jobs", [])

            if jobs is not None:

                if slug not in existing:
                    print("New valid ashby board:", slug)
                    new_valid.append(slug)

        except:
            pass

        time.sleep(0.3)

    config["ashby_companies"] = sorted(
        list(existing.union(new_valid))
    )

    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=2)

    #print("\nAdded", len(new_valid), "new companies")
    #print("Total ashby companies:", len(config["ashby_companies"]))