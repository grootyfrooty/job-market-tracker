# Step 1: get data analyst jobs in India from the Adzuna API and save them to a CSV.
import os
import time

import pandas as pd
import requests

app_id = os.environ["ADZUNA_APP_ID"]
app_key = os.environ["ADZUNA_APP_KEY"]

params = {
    "app_id": app_id,
    "app_key": app_key,
    "what_phrase": "data analyst",
    "results_per_page": 50,
    "content-type": "application/json",
}

rows = []
for page in range(1, 6):  # pages 1 to 5
    # "in" = India
    url = f"https://api.adzuna.com/v1/api/jobs/in/search/{page}"
    response = requests.get(url, params=params, timeout=30)
    if response.status_code != 200:
        # print only the code, because the full URL contains your key
        raise SystemExit(f"Request failed with status {response.status_code}")

    data = response.json()
    print("Page", page, "-", len(data["results"]), "jobs")

    for job in data["results"]:
        rows.append(
            {
                "job_id": job["id"],
                "title": job["title"],
                "company": job.get("company", {}).get("display_name"),
                "location": job.get("location", {}).get("display_name"),
                "salary_min": job.get("salary_min"),
                "salary_max": job.get("salary_max"),
                "salary_is_predicted": job.get("salary_is_predicted"),
                "posted_at": job.get("created"),
                "description": job.get("description"),
                "link": job.get("redirect_url"),
            }
        )

    time.sleep(3)  # pause between requests

print("Total matching jobs:", data["count"])

df = pd.DataFrame(rows)
df.to_csv("jobs.csv", index=False)

print("Saved", len(df), "jobs to jobs.csv")
print(df[["title", "company", "location"]].head())
