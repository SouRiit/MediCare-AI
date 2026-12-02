
import pandas as pd  # type: ignore[reportMissingModuleSource]
import os

batch1_path = "dataset/test/indian_abbreviations_batch1.csv"
batch2_path = "dataset/test/indian_abbreviations_batch2.csv"

# Load both datasets
df1 = pd.read_csv(batch1_path, encoding="utf-8-sig")
df2 = pd.read_csv(batch2_path, encoding="utf-8-sig")

# Combine both batches
final_df = pd.concat([df1, df2], ignore_index=True)

# Remove only exact duplicate rows
final_df = final_df.drop_duplicates(
    subset=["ABBREVIATION", "CONTEXT", "MEANING"]
)

# Validate dataset
print("Batch 1 records:", len(df1))
print("Batch 2 records:", len(df2))
print("Final records:", len(final_df))

assert len(df1) == 50, "Batch 1 must contain 50 records"
assert len(df2) == 50, "Batch 2 must contain 50 records"
assert len(final_df) == 100, "Final dataset must contain 100 unique examples"

assert not final_df.isnull().any().any(), "Missing values found!"

# Save final dataset
os.makedirs("dataset/test", exist_ok=True)

output_path = "dataset/test/indian_abbreviations_100.csv"
final_df.to_csv(output_path, index=False, encoding="utf-8-sig")

print("\nFinal Indian abbreviation dataset created!")
print("Total examples:", len(final_df))
print("Saved at:", output_path)

print("\nCategory distribution:")
print(final_df["CATEGORY"].value_counts())
