
import pandas as pd
import os

INPUT = "dataset/raw/healthcare_instructions_30.csv"
OUTPUT = "dataset/processed/omission_review.csv"

df = pd.read_csv(INPUT, encoding="utf-8-sig")

rows = []

for _, row in df.iterrows():
    facts = [
        fact.strip()
        for fact in str(row["CRITICAL_FACTS"]).split(";")
        if fact.strip()
    ]

    for fact in facts:
        rows.append({
            "ID": row["ID"],
            "ORIGINAL_INSTRUCTION": row["ORIGINAL_INSTRUCTION"],
            "SIMPLE_ENGLISH": row["SIMPLE_ENGLISH"],
            "SIMPLE_BENGALI": row["SIMPLE_BENGALI"],
            "CRITICAL_FACT": fact,
            "ENGLISH_PRESERVED": "",
            "BENGALI_PRESERVED": "",
            "REVIEW_NOTES": ""
        })

result = pd.DataFrame(rows)

os.makedirs("dataset/processed", exist_ok=True)
result.to_csv(OUTPUT, index=False, encoding="utf-8-sig")

print("========== OMISSION REVIEW ==========")
print("Instructions:", len(df))
print("Critical facts to review:", len(result))
print("Saved:", OUTPUT)
print("Open the CSV and mark YES or NO in the two PRESERVED columns.")
