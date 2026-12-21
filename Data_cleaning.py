import pandas as pd

# Load Dataset
df = pd.read_csv("customer_churn.csv")

print("Original Dataset Shape:", df.shape)

# 1. Check Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# 2. Check Duplicate Records
print("\nDuplicate Records:", df.duplicated().sum())

# 3. Check Data Types
print("\nData Types:")
print(df.dtypes)

# 4. Remove Duplicate Records
df = df.drop_duplicates()

# 5. Handle Missing Values
df = df.dropna()

# 6. Remove Extra Spaces from Text Columns
for column in df.select_dtypes(include="object").columns:
    df[column] = df[column].str.strip()

# 7. Convert Senior Citizen into Integer
df["Senior_Citizen"] = df["Senior_Citizen"].astype(int)

# 8. Save Cleaned Dataset
df.to_csv("cleaned_customer_churn.csv", index=False)

print("\nData Cleaning Completed Successfully!")

print("Cleaned Dataset Shape:", df.shape)