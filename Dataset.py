import pandas as pd
import numpy as np

# Random seed
np.random.seed(42)

# Number of customers
n = 1000

# Create Customer Dataset
data = {
    "Customer_ID": [f"CUST{i:04d}" for i in range(1, n + 1)],

    "Gender": np.random.choice(
        ["Male", "Female"], n
    ),

    "Senior_Citizen": np.random.choice(
        [0, 1], n, p=[0.85, 0.15]
    ),

    "Partner": np.random.choice(
        ["Yes", "No"], n
    ),

    "Dependents": np.random.choice(
        ["Yes", "No"], n
    ),

    "Tenure_Months": np.random.randint(
        0, 73, n
    ),

    "Phone_Service": np.random.choice(
        ["Yes", "No"], n, p=[0.9, 0.1]
    ),

    "Internet_Service": np.random.choice(
        ["DSL", "Fiber Optic", "No"], n
    ),

    "Contract": np.random.choice(
        ["Month-to-month", "One year", "Two year"],
        n,
        p=[0.55, 0.25, 0.20]
    ),

    "Paperless_Billing": np.random.choice(
        ["Yes", "No"], n
    ),

    "Payment_Method": np.random.choice(
        ["Electronic Check", "Credit Card",
         "Bank Transfer", "Mailed Check"], n
    ),

    "Monthly_Charges": np.random.uniform(
        20, 120, n
    ).round(2)
}

# Convert dictionary into DataFrame
df = pd.DataFrame(data)

# Calculate Total Charges
df["Total_Charges"] = (
    df["Tenure_Months"] * df["Monthly_Charges"]
).round(2)

# Generate Churn based on customer characteristics
churn_probability = (
    0.08
    + (df["Contract"] == "Month-to-month") * 0.25
    + (df["Tenure_Months"] < 12) * 0.20
    + (df["Monthly_Charges"] > 80) * 0.10
)

churn_probability = np.clip(churn_probability, 0.05, 0.85)

df["Churn"] = np.where(
    np.random.random(n) < churn_probability,
    "Yes",
    "No"
)

# Save Dataset
df.to_csv("customer_churn.csv", index=False)

print("Customer Churn Dataset Created Successfully!")
print("Total Records:", len(df))
print("\nDataset Preview:")
print(df.head())

print("\nDataset Shape:", df.shape)