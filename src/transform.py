import pandas as pd

df = pd.read_csv("data/raw/Amazon Sale Report.csv")

# standardize columns
df.columns = df.columns.str.lower().str.replace(" ", "_")

# remove duplicates
df = df.drop_duplicates()

# fill missing amount
df["amount"] = df["amount"].fillna(0)

# save clean file
df.to_csv("data/processed/amazon_clean.csv", index=False)

print("Cleaned")