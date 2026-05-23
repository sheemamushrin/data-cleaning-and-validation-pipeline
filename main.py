import pandas as pd
import re

# Load dataset
df = pd.read_csv("raw_data.csv")

print("Original Data:")
print(df)

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing names
df["Name"] = df["Name"].fillna("Unknown")

# Fill missing age with average
df["Age"] = df["Age"].fillna(df["Age"].mean())

# Standardize date format
df["Join_Date"] = pd.to_datetime(df["Join_Date"], errors="coerce")

# Clean email format
def validate_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    if pd.isna(email):
        return "Invalid"
    return email if re.match(pattern, email) else "Invalid"

df["Email"] = df["Email"].apply(validate_email)

# Remove extra spaces
df["City"] = df["City"].str.strip()

# Save cleaned data
df.to_csv("cleaned_data.csv", index=False)

print("\nCleaned Data:")
print(df)

print("\nData cleaning completed successfully!")
