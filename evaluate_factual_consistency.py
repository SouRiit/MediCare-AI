
import pandas as pd
import re
import os

INPUT = "dataset/raw/healthcare_instructions_30.csv"
OUTPUT = "dataset/processed/factual_consistency_results.csv"

df = pd.read_csv(INPUT, encoding="utf-8-sig")

def normalize_digits(text):
    bengali = "০১২৩৪৫৬৭৮৯"
    english = "0123456789"
    return str(text).translate(str.maketrans(bengali, english))

def get_numbers(text):
    text = normalize_digits(text)
    return re.findall(r"\d+(?:\.\d+)?", text)

results = []

for _, row in df.iterrows():
    original = str(row["ORIGINAL_INSTRUCTION"])
    simple = str(row["SIMPLE_ENGLISH"])
    critical = str(row["CRITICAL_FACTS"])

    original_numbers = set(get_numbers(original))
    simple_numbers = set(get_numbers(simple))

    missing_numbers = original_numbers - simple_numbers
    added_numbers = simple_numbers - original_numbers

    # Draft lexical checks against explicitly listed critical facts
    facts = [x.strip() for x in critical.split(";") if x.strip()]
    simple_lower = simple.lower()

    missing_facts = [
        fact for fact in facts
        if fact.lower() not in simple_lower
    ]

    results.append({
        "ID": row["ID"],
        "MISSING_NUMBERS": ", ".join(sorted(missing_numbers)),
        "ADDED_NUMBERS": ", ".join(sorted(added_numbers)),
        "CRITICAL_FACTS": critical,
        "FACTS_NEEDING_REVIEW": " | ".join(missing_facts),
        "NUMBER_CHECK_PASS": len(missing_numbers) == 0 and len(added_numbers) == 0
    })

result = pd.DataFrame(results)
os.makedirs("dataset/processed", exist_ok=True)
result.to_csv(OUTPUT, index=False, encoding="utf-8-sig")

print("========== FACTUAL CONSISTENCY ==========")
print("Total examples:", len(result))
print("Number check passed:", result["NUMBER_CHECK_PASS"].sum())
print("Number check failed:", (~result["NUMBER_CHECK_PASS"]).sum())
print("Records needing critical-fact review:",
      (result["FACTS_NEEDING_REVIEW"] != "").sum())
print("Saved:", OUTPUT)
print("NOTE: Critical facts require human semantic review.")
