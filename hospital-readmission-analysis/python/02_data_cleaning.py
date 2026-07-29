import pandas as pd


# Load data
df = pd.read_csv("data/raw/diabetic_data.csv")


# Remove invalid gender values
df = df[df["gender"] != "Unknown/Invalid"]


# Replace unknown race values
df["race"] = df["race"].replace("?", "Unknown")


# Create readmission category
df["readmission_status"] = df["readmitted"].replace({
    "NO": "No Readmission",
    "<30": "Readmitted <30 Days",
    ">30": "Readmitted >30 Days"
})


# Create binary KPI
df["readmitted_flag"] = df["readmitted"].apply(
    lambda x: 0 if x == "NO" else 1
)


# Convert age groups to cleaner format
df["age_group"] = df["age"].str.replace("[", "").str.replace(")", "")


# Create healthcare utilization metric
df["total_visits"] = (
    df["number_outpatient"] +
    df["number_emergency"] +
    df["number_inpatient"]
)


# Save cleaned dataset

df.to_csv(
    "data/processed/diabetic_data_cleaned.csv",
    index=False
)


print("Cleaning completed successfully!")
print(df.shape)

print("\nReadmission Status:")
print(df["readmission_status"].value_counts())

print("\nMissing values:")
print(df.isnull().sum().sort_values(ascending=False).head())