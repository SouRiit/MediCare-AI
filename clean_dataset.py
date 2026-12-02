
import pandas as pd  # type: ignore[reportMissingModuleSource]
import os

# Load original dataset
input_file = "dataset/raw/medal_sample_1000.csv"

df = pd.read_csv(input_file)

# Remove duplicate records
df = df.drop_duplicates()

# Remove rows with missing important values
df = df.dropna(
    subset=["ABSTRACT_ID", "TEXT", "LOCATION", "LABEL"]
)

# Convert location into integer
df["LOCATION"] = pd.to_numeric(
    df["LOCATION"], errors="coerce"
)

df = df.dropna(subset=["LOCATION"])
df["LOCATION"] = df["LOCATION"].astype(int)

# Extract abbreviation using word position
def extract_abbreviation(row):
    words = str(row["TEXT"]).split()
    position = row["LOCATION"]

    if 0 <= position < len(words):
        return words[position]

    return "INVALID_POSITION"

df["ABBREVIATION"] = df.apply(
    extract_abbreviation, axis=1
)

# Save cleaned dataset
os.makedirs("dataset/processed", exist_ok=True)

output_file = "dataset/processed/medal_cleaned.csv"

df.to_csv(output_file, index=False)

print("Dataset cleaning completed!")
print("Total records:", len(df))
print("\nFirst 5 records:")
print(
    df[["ABBREVIATION", "LABEL", "LOCATION"]].head()
)

print("\nInvalid positions:",
      (df["ABBREVIATION"] == "INVALID_POSITION").sum())

print("\nSaved at:", output_file)
