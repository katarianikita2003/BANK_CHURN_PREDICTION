import pandas as pd

df = pd.read_csv(
    r"data/raw/Churn_Modelling.csv"
)

print(df.shape)
print(df.columns.tolist())
print(df["Exited"].value_counts())