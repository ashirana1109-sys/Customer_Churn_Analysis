import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load Dataset
df = pd.read_csv("cleaned_customer_churn.csv")

# Create Visualizations Folder
os.makedirs("Visualizations", exist_ok=True)

sns.set_style("whitegrid")


# 1. Churn Distribution - Pie Chart

churn_counts = df["Churn"].value_counts()

plt.figure(figsize=(7, 5))
plt.pie(
    churn_counts,
    labels=churn_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Customer Churn Distribution")
plt.savefig("Visualizations/churn_distribution.png")
plt.show()


# 2. Contract-wise Churn - Bar Chart

plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="Contract",
    hue="Churn"
)

plt.title("Contract-wise Customer Churn")
plt.xlabel("Contract Type")
plt.ylabel("Number of Customers")

plt.savefig("Visualizations/contract_churn.png")
plt.show()


# 3. Gender-wise Churn - Bar Chart

plt.figure(figsize=(7, 5))

sns.countplot(
    data=df,
    x="Gender",
    hue="Churn"
)

plt.title("Gender-wise Customer Churn")
plt.xlabel("Gender")
plt.ylabel("Number of Customers")

plt.savefig("Visualizations/gender_churn.png")
plt.show()


# 4. Monthly Charges vs Churn - Box Plot

plt.figure(figsize=(7, 5))

sns.boxplot(
    data=df,
    x="Churn",
    y="Monthly_Charges"
)

plt.title("Monthly Charges vs Customer Churn")
plt.xlabel("Churn")
plt.ylabel("Monthly Charges")

plt.savefig("Visualizations/monthly_charges_churn.png")
plt.show()


# 5. Tenure vs Churn - Box Plot

plt.figure(figsize=(7, 5))

sns.boxplot(
    data=df,
    x="Churn",
    y="Tenure_Months"
)

plt.title("Customer Tenure vs Churn")
plt.xlabel("Churn")
plt.ylabel("Tenure (Months)")

plt.savefig("Visualizations/tenure_churn.png")
plt.show()


print("All 5 Visualizations Created Successfully!")