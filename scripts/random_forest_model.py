import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)

# Load data
df = pd.read_csv(
    r"data/clean/churn_clean.csv"
)

# Features
X = df.drop("Exited", axis=1)

# Target
y = df["Exited"]

# Train Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Random Forest
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

model.fit(X_train, y_train)

# Prediction
y_pred = model.predict(X_test)

print("\nAccuracy:")
print(
    accuracy_score(y_test, y_pred)
)

print("\nConfusion Matrix:")
print(
    confusion_matrix(y_test, y_pred)
)

print("\nClassification Report:")
print(
    classification_report(
        y_test,
        y_pred
    )
)

# Feature Importance
importance = pd.DataFrame({
    "Feature": X.columns,
    "Importance": model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print("\nTop Features:")
print(
    importance.head(10)
)