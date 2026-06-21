import pandas as pd

df = pd.read_csv(
    r"data/raw/Churn_Modelling.csv"
)

dashboard_df = df[
    [
        "CreditScore",
        "Geography",
        "Gender",
        "Age",
        "Tenure",
        "Balance",
        "NumOfProducts",
        "HasCrCard",
        "IsActiveMember",
        "EstimatedSalary",
        "Exited"
    ]
]

dashboard_df.to_csv(
    r"data/clean/dashboard_dataset.csv",
    index=False
)

print("Shape:", dashboard_df.shape)
print(dashboard_df.head())