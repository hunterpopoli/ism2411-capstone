"""
ISM2411 Capstone — Capstone Finance Analysis
Author: Hunter Popoli
Date:   December 3rd 2026

Business Questions:
  1. What is the average profits for each loan status?
  2. What are the default percentages for each industry?
  3. What are the default percentages for each region?

AI Disclosure: Copy and pasted skeleton into AI, told to explain to me like I am 8 years old.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ── 1. LOAD ───────────────────────────────────────────────────
DATA_FILE = "data/capstone_finance.csv"   # ← your dataset's file
df = pd.read_csv(DATA_FILE)
df.columns = df.columns.str.lower().str.replace(" ", "_")
print("Original dataset")
# Converting text into numbers:
df["loan_amount"] = (
    df["loan_amount"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
)

df["loan_amount"] = pd.to_numeric(
    df["loan_amount"], errors="coerce"
)

# Convert profits into numbers
df["profit"] = (
    df["profit"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
)

df["profit"] = pd.to_numeric(
    df["profit"], errors="coerce"
)

print("Money columns converted")
print(df[["loan_amount", "profit"]].describe())

# converting application dates to datetime format
df["application_date"] = pd.to_datetime(
    df["application_date"], errors="coerce"
)

# Check date conversion
print("Dates Converted")
print("Missing dates:", df["application_date"].isnull().sum())
print("Earliest date:", df["application_date"].min())
print("Latest date:", df["application_date"].max())

# Filling missing info
# missing dates
df["application_date"] = df["application_date"].fillna(
    df["application_date"].mode()[0]
)

# Fill missing regions
df["region"] = df["region"].fillna("Unknown")

# Fill missing credit scores with the median
df["credit_score"] = df["credit_score"].fillna(
    df["credit_score"].median()
)

# Check missing values after cleaning
print("Missing values after cleaning")
print(df.isnull().sum())

print("Raw shape:", df.shape)
print(df.head())
df.info()
print("Missing Values")
print(df.isnull().sum())
print("Summary")
print(df.describe())

print("Updated Column Names")
print(df.columns.tolist())

# Checking for duplicate rows
print("Duplicate Rows")
print("Number of duplicates:", df.duplicated().sum())

# Checking for duplicate loan IDs
print("Duplicate Loan IDs")
print("Duplicate loan IDs:", df["loan_id"].duplicated().sum())

# Removing duplicates
df = df.drop_duplicates(subset="loan_id", keep="first")

# Check the cleaned dataset
print("Results after removing duplicates")
print("Rows remaining:", len(df))
print("Duplicate loan IDs remaining:", df["loan_id"].duplicated().sum())

# Check loan status categories
print("Loan status counts:")
print(df["loan_status"].value_counts())

# Industry counts
print("Industry counts")
print(df["industry"].value_counts())

# Cleaning industry column
df["industry"] = df["industry"].str.strip().str.lower()

# Fix inconsistent spelling
df["industry"] = df["industry"].replace({
    "resturants": "restaurants",
    "constrction": "construction"
})

# Capitalize industry names consistently
df["industry"] = df["industry"].str.title()

# Check cleaned industry counts
print("Cleaned industry column:")
print(df["industry"].value_counts())

# Checking region columns
print("Region counts:")
print(df["region"].value_counts()) # already clean

# Checking loan amounts
print("Loan amount summary:")
print(df["loan_amount"].describe())

# analyzing loan profits
print("Profits summary:")
print(df["profit"].describe())

# Counting positive and negative loan profits
print("Profits counts:")
print("Profitable loans:", (df["profit"] > 0).sum())
print("Unprofitable loans:", (df["profit"] < 0).sum())
print("Break-even loans:", (df["profit"] == 0).sum())


# Comparing loan amounts by loan status
print("Average loan amount by loan status:")
print(df.groupby("loan_status")["loan_amount"].mean())

# 1st Chart
# QUESTION: What is the average profits for each loan status?
# Finding average profit for each loan status
print("Average profit by loan status")
print(df.groupby("loan_status")["profit"].mean())
# Average profit by loan status chart
average_profit = df.groupby("loan_status")["profit"].mean()

plt.figure(figsize=(9, 5))
average_profit.plot(kind="bar")

plt.title("Average Profit by Loan Status")
plt.xlabel("Loan Status")
plt.ylabel("Average Profit ($)")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("charts/average_profit_by_status.png")
# Loan status: Current loans average $6,116 in profit, Late loans average $5,885, Paid off loans average $4,480, and Default loans average a loss of $52,497.

# Comparing loan status with profits
df["profit_category"] = df["profit"].apply(
    lambda x: "Profitable" if x > 0
    else "Unprofitable" if x < 0
    else "Break-even"
)

print("Profitability by loan status")
print(pd.crosstab(df["loan_status"], df["profit_category"]))

# 2nd Chart
# QUESTION: What are the default percentages for each industry?
# Calculate default percentage by industry
default_by_industry = pd.crosstab(
    df["industry"],
    df["loan_status"],
    normalize="index"
) * 100

print("Default percentage by industry")
print(default_by_industry["Default"].sort_values(ascending=False))
# Constructing chart
plt.figure(figsize=(10, 6))

default_by_industry["Default"].sort_values().plot(
    kind="barh"
)

plt.title("Default Rate by Industry")
plt.xlabel("Default Rate (%)")
plt.ylabel("Industry")
plt.tight_layout()

plt.savefig("charts/default_rate_by_industry.png")
# Restaurants have a default rate of 19.8%, Construction: 13.6%, Retail: 11.9%, Transportation: 10.8%, Agriculture: 10.7%, Tech: 5.3%, Profesional services: 5.2%, Healthcare: 5.0%.

# 3rd Chart
# QUESTION: What are the default percentages for each region?
# Calculate default percentage by region
default_by_region = pd.crosstab(
    df["region"],
    df["loan_status"],
    normalize="index"
) * 100

print("Default percentage for each region")
print(default_by_region["Default"].sort_values(ascending=False))

# Constructing Chart
plt.figure(figsize=(9, 5))

default_by_region["Default"].sort_values().plot(
    kind="barh"
)

plt.title("Default Rate by Region")
plt.xlabel("Default Rate (%)")
plt.ylabel("Region")
plt.tight_layout()

plt.savefig("charts/default_rate_by_region.png")
# Unknown regions have a default rate of 14.8%, South Florida: 11.0%, Central Florida: 10.8%, North Florida: 9.8%, and Tampa Bay: 9.3%.

# Checking impossible values
print("Employee count summary:")
print(df["employees"].describe())

print("Loans with more than 1000 employees:")
print(df[df["employees"] > 1000][
    ["loan_id", "industry", "employees", "loan_status"]
])
# Investigate zero employee counts
print("Loans with 0 employees")
print("Count:", (df["employees"] == 0).sum())

print("Employee count frequencie")
print(df["employees"].value_counts().sort_index().head(15))

# Check zero-employee loans by industry
zero_employees = df[df["employees"] == 0]

print("Zero employees by industry")
print(zero_employees["industry"].value_counts())

print("Zero employees by loan status")
print(zero_employees["loan_status"].value_counts())
# Keep in mind, zero employee businesses could be businesses operated by owners individually, no employees.
# Unusual values of 9,999 should be left and documented as values requiring verification.

# SAVING CLEANED DATA
df.to_csv("data/cleaned_capstone_finance.csv", index=False)
print("\nCapstone complete. Clean data saved to data/clean_capstone_finance.csv")