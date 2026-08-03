import pandas as pd
from pathlib import Path

# Resolve paths relative to this script so the CSV is found when run from any cwd
BASE_DIR = Path(__file__).resolve().parent
# Load dataset
df = pd.read_csv(BASE_DIR / "student_scores.csv")
print("Original Dataset")
print(df)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Remove missing values
df = df.dropna()

# Check duplicate rows
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Remove duplicates
df = df.drop_duplicates()

# Dataset statistics
print("\nDataset Statistics:")
print(df.describe())

# Display cleaned dataset
print("\nClean Dataset:")
print(df)

# Save cleaned dataset
df.to_csv(BASE_DIR / "clean_student_scores.csv", index=False)

print("\nClean dataset saved successfully!")