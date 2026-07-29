import pandas as pd

# Load dataset
df = pd.read_csv("data/raw/diabetic_data.csv")

print("=" * 50)
print("FIRST 5 ROWS")
print("=" * 50)
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicates:")
print(df.duplicated().sum())

print("\nBasic Statistics:")
print(df.describe(include="all"))

print("\nReadmission Distribution:")
print(df["readmitted"].value_counts())

print("\nAge Distribution:")
print(df["age"].value_counts())

print("\nGender Distribution:")
print(df["gender"].value_counts())

print(df["readmitted"].unique())
print(df["gender"].unique())
print(df["race"].unique())