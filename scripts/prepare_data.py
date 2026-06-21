import pandas as pd

df = pd.read_csv(
    r"data/raw/Churn_Modelling.csv"
)

# Remove unnecessary columns
df = df.drop(
    columns=[
        "RowNumber",
        "CustomerId",
        "Surname"
    ]
)

# Convert Gender
df["Gender"] = df["Gender"].map(
    {
        "Male": 1,
        "Female": 0
    }
)

# One-hot encode Geography
df = pd.get_dummies(
    df,
    columns=["Geography"],
    drop_first=True
)

# Save cleaned data
df.to_csv(
    r"data/clean/churn_clean.csv",
    index=False
)

print("Shape:", df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nMissing Values:")
print(df.isnull().sum().sum())