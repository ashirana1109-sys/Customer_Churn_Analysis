import pandas as pd

# Load Cleaned Dataset
df = pd.read_csv("cleaned_customer_churn.csv")

# 1. Dataset Overview
print("CUSTOMER CHURN ANALYSIS")
print("========================")

print("\nDataset Shape:", df.shape)

# 2. Total Customers
total_customers = len(df)
print("\nTotal Customers:", total_customers)

# 3. Churned Customers
churned_customers = (df["Churn"] == "Yes").sum()
print("Churned Customers:", churned_customers)

# 4. Customers Who Stayed
active_customers = (df["Churn"] == "No").sum()
print("Customers Who Stayed:", active_customers)

# 5. Churn Rate
churn_rate = (churned_customers / total_customers) * 100

print("Churn Rate:", round(churn_rate, 2), "%")

# 6. Average Monthly Charges
print(
    "\nAverage Monthly Charges:",
    round(df["Monthly_Charges"].mean(), 2)
)

# 7. Average Tenure
print(
    "Average Tenure:",
    round(df["Tenure_Months"].mean(), 2),
    "Months"
)

# 8. Contract-wise Churn
print("\nContract-wise Churn:")
print(pd.crosstab(df["Contract"], df["Churn"]))

# 9. Churn by Gender
print("\nGender-wise Churn:")
print(pd.crosstab(df["Gender"], df["Churn"]))

# 10. Average Charges by Churn
print("\nAverage Monthly Charges by Churn:")
print(df.groupby("Churn")["Monthly_Charges"].mean().round(2))

# 11. Average Tenure by Churn
print("\nAverage Tenure by Churn:")
print(df.groupby("Churn")["Tenure_Months"].mean().round(2))