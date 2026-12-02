
import pandas as pd
import textstat
import os

INPUT_FILE = "dataset/raw/healthcare_instructions_30.csv"
OUTPUT_FILE = "dataset/processed/readability_results.csv"

df = pd.read_csv(INPUT_FILE, encoding="utf-8-sig")

results = []

for _, row in df.iterrows():
    original = str(row["ORIGINAL_INSTRUCTION"])
    simple = str(row["SIMPLE_ENGLISH"])

    original_score = textstat.flesch_kincaid_grade(original)
    simple_score = textstat.flesch_kincaid_grade(simple)

    results.append({
        "ID": row["ID"],
        "ORIGINAL_GRADE": round(original_score, 2),
        "SIMPLE_GRADE": round(simple_score, 2),
        "GRADE_IMPROVED": simple_score < original_score
    })

result_df = pd.DataFrame(results)

os.makedirs("dataset/processed", exist_ok=True)
result_df.to_csv(OUTPUT_FILE, index=False)

print("========== READABILITY EVALUATION ==========")
print("Total examples:", len(result_df))
print("Original average grade:",
      round(result_df["ORIGINAL_GRADE"].mean(), 2))
print("Simple English average grade:",
      round(result_df["SIMPLE_GRADE"].mean(), 2))
print("Examples with improved grade:",
      result_df["GRADE_IMPROVED"].sum())
print("Saved:", OUTPUT_FILE)
