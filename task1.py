import pandas as pd

# 1. Load the dataset
df = pd.read_csv("StudentsPerformance.csv")

# Display first and last few records
print("First 5 records:")
print(df.head())

print("\nLast 5 records:")
print(df.tail())

# 2. Manually identify feature types (based on inspection)
numerical_features = ["math score", "reading score", "writing score"]
categorical_features = [
    "gender",
    "race/ethnicity",
    "parental level of education",
    "lunch",
    "test preparation course"
]

print("\nNumerical Features:", numerical_features)
print("Categorical Features:", categorical_features)

# 3. Dataset structure and statistics
print("\nDataset Info:")
df.info()

print("\nStatistical Summary:")
print(df.describe())

# 4. Unique values in categorical columns
print("\nUnique values in categorical features:")
for col in categorical_features:
    print(f"\n{col}:")
    print(df[col].unique())

# 5. Identify target and input features
target_variable = "math score"
input_features = [col for col in df.columns if col != target_variable]

print("\nTarget Variable:", target_variable)
print("Input Features:", input_features)

# 6. Dataset size analysis
print("\nDataset Size:")
print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")

# 7. Data quality checks
print("\nMissing Values:")
print(df.isnull().sum())

print("\nClass Distribution (Gender example):")
print(df["gender"].value_counts(normalize=True))
