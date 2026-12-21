import pandas as pd

# Load Dataset
df = pd.read_csv("cleaned_customer_churn.csv")

print("CUSTOMER CHURN - BUSINESS INSIGHTS")
print("=" * 40)

# 1. Overall Churn Rate
churn_rate = (df["Churn"] == "Yes").mean() * 100

print("\n1. Overall Churn Rate:")
print(round(churn_rate, 2), "%")

# 2. Contract-wise Churn Rate
print("\n2. Contract-wise Churn Rate:")

contract_churn = df.groupby("Contract")["Churn"].apply(
    lambda x: (x == "Yes").mean() * 100
)

print(contract_churn.round(2))

# 3. Average Tenure
print("\n3. Average Tenure by Churn:")

print(
    df.groupby("Churn")["Tenure_Months"]
    .mean()
    .round(2)
)

# 4. Average Monthly Charges
print("\n4. Average Monthly Charges by Churn:")

print(
    df.groupby("Churn")["Monthly_Charges"]
    .mean()
    .round(2)
)

# 5. Customer Churn by Internet Service
print("\n5. Churn by Internet Service:")

print(pd.crosstab(df["Internet_Service"], df["Churn"]))

print("\nBusiness Insights Analysis Completed!")