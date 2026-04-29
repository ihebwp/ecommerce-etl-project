import pandas as pd
from sqlalchemy import create_engine

df = pd.read_csv("data/processed/amazon_clean.csv")

engine = create_engine("postgresql://postgres:yourpassword@localhost:5432/ecommerce_db")

df.to_sql("amazon_sales", engine, if_exists="replace", index=False)

print("Loaded to PostgreSQL")