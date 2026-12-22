# Step 5: dashboard. Reads the jobs table from Postgres (Neon) and shows charts.
import os

import pandas as pd
import streamlit as st
from sqlalchemy import create_engine

st.set_page_config(page_title="Data Analyst Job Market - India", layout="wide")

# The database address comes from Streamlit secrets (online) or DATABASE_URL (your Mac)
if "DATABASE_URL" in os.environ:
    db_url = os.environ["DATABASE_URL"]
else:
    db_url = st.secrets["DATABASE_URL"]

engine = create_engine(db_url)
df = pd.read_sql("SELECT * FROM jobs", engine)

df["posted_at"] = pd.to_datetime(df["posted_at"])
df["city"] = df["city"].replace("India", "City not given")
df["salary_is_predicted"] = df["salary_is_predicted"].astype(str).isin(["1", "1.0", "True", "true"])

st.title("Data Analyst Job Market - India")
st.caption("Data: The Adzuna API (https://www.adzuna.co.uk). Updated daily.")

# Top numbers
col1, col2, col3 = st.columns(3)
col1.metric("Jobs collected", len(df))
col2.metric("Companies", df["company"].nunique())
col3.metric("Latest post", str(df["posted_at"].max().date()))

# Skills
skills = ["sql", "python", "power_bi", "excel", "tableau"]
skill_counts = df[skills].sum().sort_values(ascending=False)
skill_share = (skill_counts / len(df) * 100).round(1)

st.subheader("Skills mentioned in job previews")
st.caption(
    "Adzuna only gives the first ~500 characters of each post, "
    "so real numbers are probably higher."
)
st.bar_chart(skill_share)
st.caption("Percent of jobs mentioning each skill")

# Cities
st.subheader("Top cities")
city_counts = df["city"].value_counts().head(10)
st.bar_chart(city_counts)

# Salary
st.subheader("Salary (INR per year)")
salary_df = df.dropna(subset=["salary_min", "salary_max"]).copy()
salary_df["salary_mid"] = (salary_df["salary_min"] + salary_df["salary_max"]) / 2
salary_df["type"] = salary_df["salary_is_predicted"].map({True: "Adzuna estimate", False: "Stated in the job post"})

for salary_type, group in salary_df.groupby("type"):
    st.write(f"**{salary_type}** - {len(group)} jobs, median {int(group['salary_mid'].median()):,}")

st.bar_chart(salary_df["salary_mid"].round(-5).value_counts().sort_index())
st.caption("Number of jobs by salary (rounded to the nearest 1 lakh)")

# Jobs per day
st.subheader("Jobs posted per day")
per_day = df.groupby(df["posted_at"].dt.date).size()
st.line_chart(per_day)

# Raw data
st.subheader("Browse the jobs")
st.dataframe(df[["title", "company", "city", "salary_min", "salary_max", "posted_at", "link"]])
