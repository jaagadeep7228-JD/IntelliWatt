
import pandas as pd

# Load the generated industrial energy dataset
df = pd.read_csv("../dataset/industrial_energy_qa.csv")

# Check dataset information
print("Dataset shape:", df.shape)
print("\nColumn names:")
print(df.columns.tolist())

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Display sample questions and answers
print("\nSample records:")
print(df.head())

# Check for duplicate questions
print("\nDuplicate questions:", df["enhanced_prompt"].duplicated().sum())

   
