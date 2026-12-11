
import pandas as pd

# Load generated dataset
df = pd.read_csv("../dataset/industrial_energy_qa.csv")

# Remove rows with missing questions or answers
df = df.dropna(subset=["enhanced_prompt", "enhanced_completion"])

# Remove duplicate questions
df = df.drop_duplicates(subset=["enhanced_prompt"])

# Remove empty questions and answers
df["enhanced_prompt"] = df["enhanced_prompt"].astype(str).str.strip()
df["enhanced_completion"] = df["enhanced_completion"].astype(str).str.strip()

df = df[
    (df["enhanced_prompt"] != "") &
    (df["enhanced_completion"] != "")
]

# Save cleaned dataset
df.to_csv("../dataset/industrial_energy_qa_cleaned.csv", index=False)

print("Dataset cleaning completed!")
print("Final number of records:", len(df))
print("Saved cleaned dataset successfully.")
