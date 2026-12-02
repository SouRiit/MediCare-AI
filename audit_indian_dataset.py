
import pandas as pd

path = "dataset/test/indian_abbreviations_100.csv"

df = pd.read_csv(path, encoding="utf-8-sig")

print("========== DATASET QUALITY AUDIT ==========")

print("\nTotal records:", len(df))

print("\nMissing values:")
print(df.isnull().sum())

print("\nExact duplicate rows:", df.duplicated().sum())

print(
    "Duplicate abbreviation-context pairs:",
    df.duplicated(subset=["ABBREVIATION", "CONTEXT"]).sum()
)

print("\nRepeated abbreviations with different meanings:")
counts = df.groupby("ABBREVIATION")["MEANING"].nunique()
repeated = counts[counts > 1]

if len(repeated) > 0:
    for abbreviation in repeated.index:
        print(f"\n{abbreviation}:")
        rows = df[df["ABBREVIATION"] == abbreviation]
        for _, row in rows.iterrows():
            print("Context:", row["CONTEXT"])
            print("Meaning:", row["MEANING"])
else:
    print("No repeated abbreviations found.")

print("\nCategory distribution:")
print(df["CATEGORY"].value_counts())

print("\n========== AUDIT COMPLETED ==========")
