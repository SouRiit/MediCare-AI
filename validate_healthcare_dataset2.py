
import pandas as pd
import re
import os

FILE = "dataset/raw/healthcare_instructions_30.csv"

if not os.path.exists(FILE):
    print("ERROR: Dataset file not found. Run create_more_healthcare_data.py first.")
    raise SystemExit

df = pd.read_csv(FILE, encoding="utf-8-sig")
df.columns = df.columns.str.strip()

required = [
    "ID", "ORIGINAL_INSTRUCTION",
    "SIMPLE_ENGLISH", "SIMPLE_BENGALI", "CRITICAL_FACTS"
]

print("========== HEALTHCARE DATA VALIDATION ==========")

missing_columns = [c for c in required if c not in df.columns]

if missing_columns:
    print("Missing columns:", missing_columns)
    raise SystemExit

print("Total records:", len(df))
print("Duplicate IDs:", df["ID"].duplicated().sum())

empty_count = df[required].isna().sum().sum()
print("Empty cells:", empty_count)

def normalize_digits(text):
    bengali_digits = "০১২৩৪৫৬৭৮৯"
    english_digits = "0123456789"
    return str(text).translate(str.maketrans(bengali_digits, english_digits))

def extract_numbers(text):
    text = normalize_digits(text)
    return re.findall(r"\d+(?:\.\d+)?", text)

number_errors = []

for _, row in df.iterrows():
    original_numbers = extract_numbers(row["ORIGINAL_INSTRUCTION"])

    for column in ["SIMPLE_ENGLISH", "SIMPLE_BENGALI"]:
        translated_numbers = extract_numbers(row[column])

        missing = [
            n for n in original_numbers
            if n not in translated_numbers
        ]

        if missing:
            number_errors.append({
                "ID": row["ID"],
                "COLUMN": column,
                "MISSING_NUMBERS": missing
            })

print("Number consistency errors:", len(number_errors))

for error in number_errors:
    print(error)

if (
    len(df) == 30
    and df["ID"].duplicated().sum() == 0
    and empty_count == 0
    and len(number_errors) == 0
):
    print("\nRESULT: STRUCTURAL VALIDATION PASSED")
else:
    print("\nRESULT: REVIEW REQUIRED")

print("NOTE: This checks structure and numbers only, not clinical meaning.")
