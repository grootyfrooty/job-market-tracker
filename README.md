# Data Analyst Job Market Tracker (India)

A daily data pipeline and dashboard that shows which skills, cities and salaries show up in data analyst job posts in India.

**Question I wanted to answer:** what should someone learn to get a data analyst job in India right now?

![Dashboard overview](screenshots/dashboard-skills.png)

## Findings

Based on 250 job posts collected in December 2026 (out of 1,389 matching "data analyst" on Adzuna). [Update these numbers as the dataset grows.]

- **SQL is the most mentioned skill**: 53 jobs (21%), ahead of Python (31, 12%), Power BI (26, 10%), Excel (21, 8%) and Tableau (10, 4%).
- **Bangalore leads**: 72 jobs (29%), well ahead of Mumbai (19), Pune (12) and Hyderabad (10). Another 77 posts only say "India", so they have no city.
- **Only about 40% of posts show a salary** (99 of 250).
- [Add one sentence about the low-salary jobs here after checking them.]

## How it works

```
Adzuna API  ->  extract_jobs.py  ->  clean_jobs.py  ->  load_jobs.py  ->  Neon PostgreSQL  ->  Power BI
                      (GitHub Actions runs all three every day at 8:00 AM IST)
```

| Step | File | What it does |
|---|---|---|
| Extract | `extract_jobs.py` | Gets 5 pages (250 posts) of "data analyst" jobs in India from the Adzuna API and saves `jobs.csv` |
| Clean | `clean_jobs.py` | Removes duplicates, fills missing values, takes the city from the location, and flags which skills each post mentions |
| Load | `load_jobs.py` | Adds only new jobs to a PostgreSQL table on Neon, so each day's run adds to the history |
| Schedule | `.github/workflows/jobs.yml` | Runs the three scripts daily on GitHub Actions |
| Dashboard | Power BI | Reads the table from Neon and shows skills, cities, salaries and jobs per day |

## Tech stack

Python (requests, pandas, SQLAlchemy) · PostgreSQL (Neon) · GitHub Actions · Power BI

## Limits of the data

- **Skills come from a preview.** Adzuna returns only the first ~500 characters of each post, so skill counts are "mentioned in the preview" and the true numbers are probably higher.
- **Skills are found by keyword.** A job that says "SQL" is counted, even if it's only a nice-to-have.
- **Some listings are old.** Posts from months or years ago can still be open, so the jobs-per-day chart is filtered to the last 60 days.
- **Many posts have no city**, and only about 40% show a salary. Adzuna did not mark any salary in this data as an estimate.
- **Each job is counted once.** The dashboard unpivots the skill columns, so it counts distinct job IDs.

## Run it yourself

1. Get a free API key at [developer.adzuna.com](https://developer.adzuna.com/signup).
2. Create a free PostgreSQL database on [Neon](https://neon.tech).
3. Install and run:

```bash
pip install -r requirements.txt
export ADZUNA_APP_ID="your-id"
export ADZUNA_APP_KEY="your-key"
export DATABASE_URL="your-neon-connection-string"
python extract_jobs.py
python clean_jobs.py
python load_jobs.py
```

To run it daily, add the same three values as repository secrets (`ADZUNA_APP_ID`, `ADZUNA_APP_KEY`, `DATABASE_URL`) in GitHub under **Settings → Secrets and variables → Actions**.

## Data source

Job data: [The Adzuna API](https://www.adzuna.co.uk). Used for personal research, with credit to Adzuna as required by their terms.


**Live dashboard:** 
https://job-market-tracker-k8mzzm772v53vkvpwrakpv.streamlit.app/
