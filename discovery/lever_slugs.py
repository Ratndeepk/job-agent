import requests
import json
import time
from pathlib import Path


def update_lever():

    CONFIG_FILE = Path(__file__).resolve().parent.parent / "config.json"

    candidates = [
        "palantir",
        "docker",
        "elastic",
        "unity",
        "rippling",
        "zapier",
        "circleci",
        "scale",
        "robinhood",
        "figma",
        "brex",
        "plaid",
        "affirm",
        "coursera"
    ]

    with open(CONFIG_FILE) as f:
        config = json.load(f)

    existing = set(config.get("lever_companies", []))

    new_valid = []

    for slug in candidates:

        url = f"https://api.lever.co/v0/postings/{slug}"

        try:
            r = requests.get(url, timeout=10)

            if r.status_code != 200:
                continue

            data = r.json()

            if isinstance(data, list):

                if slug not in existing:
                    print("New valid lever board:", slug)
                    new_valid.append(slug)

        except:
            pass

        time.sleep(0.3)

    config["lever_companies"] = sorted(
        list(existing.union(new_valid))
    )

    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=2)

    #print("\nAdded", len(new_valid), "new companies")
    #print("Total lever companies:", len(config["lever_companies"]))


# allows running the file directly
if __name__ == "__main__":
    update_lever()