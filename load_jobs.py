# Step 3: load jobs_clean.csv into Postgres (Neon). Only new jobs are added.
import os

import pandas as pd
from sqlalchemy import create_engine, inspect

engine = create_engine(os.environ["DATABASE_URL"])

df = pd.read_csv("jobs_clean.csv")

# If the table already exists, skip the jobs that are already in it
if inspect(engine).has_table("jobs"):
    old = pd.read_sql("SELECT job_id FROM jobs", engine)
    df = df[~df["job_id"].astype(str).isin(old["job_id"].astype(str))]

df.to_sql("jobs", engine, if_exists="append", index=False)

total = pd.read_sql("SELECT COUNT(*) AS n FROM jobs", engine)["n"][0]
print("New jobs added:", len(df))
print("Total jobs in database:", total)
