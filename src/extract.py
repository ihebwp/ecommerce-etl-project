import pandas as pd

amazon = pd.read_csv("data/raw/Amazon Sale Report.csv")

print(amazon.head())
print(amazon.shape)