import pandas as pd

# Load dataset
df = pd.read_csv('Diwali Sales Data.csv')

# Basic info
print("Dataset Shape:", df.shape)
print("\nColumns:\n", df.columns)

# Check missing values
print("\nMissing Values:\n", df.isnull().sum())

# Gender-wise sales
gender_sales = df.groupby("Gender")["Amount"].sum()
print("\nGender-wise Sales:\n", gender_sales)

# Age group analysis
age_sales = df.groupby("Age Group")["Amount"].sum()
print("\nAge Group-wise Sales:\n", age_sales)
