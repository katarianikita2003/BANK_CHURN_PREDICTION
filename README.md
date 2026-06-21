# Bank Customer Churn Prediction & Analytics

## Overview

This project focuses on predicting customer churn in a banking environment using Machine Learning and visualizing customer behavior through an interactive Power BI dashboard.

The objective is to identify customers who are likely to leave the bank and uncover business insights that can help improve customer retention strategies.

---

## Problem Statement

Customer churn is one of the biggest challenges faced by financial institutions.

This project aims to:

- Predict whether a customer is likely to leave the bank.
- Identify key factors influencing churn.
- Build an interactive dashboard for business decision-making.
- Compare Machine Learning models for churn prediction.

---

## Dataset

Dataset: Bank Customer Churn Dataset

Records: 10,000 Customers

Features:

- Credit Score
- Geography
- Gender
- Age
- Tenure
- Balance
- Number of Products
- Credit Card Ownership
- Active Membership Status
- Estimated Salary
- Exited (Target Variable)

Target Variable:

- Exited = 1 → Customer Churned
- Exited = 0 → Customer Retained

---

## Project Architecture

```text
BANK_CHURN_PREDICTION
│
├── data
│   ├── raw
│   │   └── Churn_Modelling.csv
│   │
│   └── clean
│       └── churn_clean.csv
│
├── scripts
│   ├── check_data.py
│   ├── prepare_data.py
│   ├── logistic_regression_model.py
│   ├── random_forest_model.py
│   └── create_dashboard_dataset.py
│
├── dashboard
│   └── Bank_Customer_Churn.pbix
│
├── reports
│
└── README.md
```

---

## Technologies Used

### Programming

- Python
- Pandas
- NumPy

### Machine Learning

- Scikit-Learn
- Logistic Regression
- Random Forest Classifier

### Data Visualization

- Power BI

### Development Tools

- VS Code
- Git
- GitHub

---

## Data Preprocessing

Performed the following steps:

- Removed unnecessary columns:
  - RowNumber
  - CustomerId
  - Surname

- Encoded categorical variables:
  - Gender
  - Geography

- Checked missing values

- Prepared clean dataset for Machine Learning

- Created dashboard-ready dataset

---

## Machine Learning Models

### Logistic Regression

Accuracy:

```text
81.10%
```

Classification Report:

```text
Precision (Churn): 55%
Recall (Churn): 20%
F1 Score: 29%
```

---

### Random Forest

Accuracy:

```text
86.75%
```

Classification Report:

```text
Precision (Churn): 76%
Recall (Churn): 47%
F1 Score: 58%
```

Best Performing Model:

```text
Random Forest Classifier
```

---

## Feature Importance (Random Forest)

Top churn-driving factors:

| Feature | Importance |
|----------|------------|
| Age | 0.238 |
| Estimated Salary | 0.147 |
| Credit Score | 0.143 |
| Balance | 0.139 |
| Number of Products | 0.131 |

---

## Power BI Dashboard

The dashboard provides:

### KPIs

- Total Customers
- Churned Customers
- Churn Rate (%)
- Average Balance
- Average Credit Score

### Visualizations

- Churn by Geography
- Churn by Gender
- Churn by Age Group
- Churn by Credit Score Segment
- Churn by Activity Status
- Churn by Number of Products
- Churn by Balance Group

### Filters

- Geography
- Gender
- Age Group

---

## Key Insights

### Customer Churn Rate

- Overall churn rate is approximately 20.37%.

### Age Impact

- Customers aged 40–49 exhibit the highest churn tendency.

### Customer Activity

- Inactive customers are significantly more likely to churn.

### Geography Impact

- Churn is concentrated in specific geographic regions.

### Product Usage

- Customers with fewer banking products show higher churn behavior.

---

## Business Value

This project helps banks:

- Identify high-risk customers.
- Improve retention strategies.
- Reduce customer acquisition costs.
- Understand churn drivers.
- Support data-driven business decisions.

---

## How to Run

### Clone Repository

```bash
git clone http://github.com/katarianikita2003/BANK_CHURN_PREDICTION.git
```

### Install Dependencies

```bash
pip install pandas numpy scikit-learn matplotlib seaborn
```

### Run Data Preparation

```bash
python scripts/prepare_data.py
```

### Train Logistic Regression

```bash
python scripts/logistic_regression_model.py
```

### Train Random Forest

```bash
python scripts/random_forest_model.py
```

---

## Resume Highlights

- Built a customer churn prediction system using Machine Learning.
- Achieved 86.75% accuracy using Random Forest.
- Performed feature engineering and customer segmentation.
- Developed an interactive Power BI dashboard with business insights.
- Identified key churn drivers including age, balance, activity status, and credit score.

---

## Future Improvements

- Hyperparameter tuning
- XGBoost implementation
- Model deployment using Flask
- Real-time churn prediction API
- Advanced customer segmentation

---

## Author

**Nikita Saini**
B.Tech
National Institute of Technology Kurukshetra

Skills:
Python • SQL • Power BI • Machine Learning • Data Analytics • Scikit-Learn

## DASHBOARD
![Dashboard](dashboard/dashboard.png)