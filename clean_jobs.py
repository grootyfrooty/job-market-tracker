# Step 2: clean jobs.csv and mark which skills each job mentions.
import pandas as pd

df = pd.read_csv("jobs.csv")

# Clean
df = df.drop_duplicates(subset="job_id")
df["company"] = df["company"].fillna("Unknown")
df["description"] = df["description"].fillna("")
df["posted_at"] = pd.to_datetime(df["posted_at"]).dt.date
df["city"] = df["location"].str.split(",").str[0]

# Look for each skill in the title and description.
# \b means "whole word only", so "excel" does not match "excellent".
text = (df["title"] + " " + df["description"]).str.lower()

skills = {
    "sql": r"\bsql\b",
    "excel": r"\bexcel\b",
    "python": r"\bpython\b",
    "power_bi": r"\bpower ?bi\b",
    "tableau": r"\btableau\b",
}

for name, pattern in skills.items():
    df[name] = text.str.contains(pattern)

df.to_csv("jobs_clean.csv", index=False)

print("Jobs:", len(df))
print("\nJobs mentioning each skill:")
print(df[list(skills)].sum().sort_values(ascending=False))
print("\nTypical description length:", int(df["description"].str.len().median()))
print("Jobs with a salary:", df["salary_min"].notna().sum())
