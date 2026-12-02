
import csv
import re

file_path = "dataset/raw/healthcare_instructions.csv"

with open(file_path, encoding="utf-8-sig", newline="") as csv_file:
    reader = csv.DictReader(csv_file)
    reader.fieldnames = [name.strip() for name in reader.fieldnames]
    rows = list(reader)

print("Available Columns:", reader.fieldnames)


def extract_numbers(text):
    # Convert Bengali digits to English digits
    bengali_digits = "০১২৩৪৫৬৭৮৯"
    english_digits = "0123456789"

    translation = str.maketrans(
        bengali_digits,
        english_digits
    )

    text = str(text).translate(translation)

    return re.findall(
        r'\d+(?:\.\d+)?\s*°?\s*[A-Za-z%]*',
        text
    )


print("\nHealthcare Dataset Safety Check")
print("--------------------------------")

for row in rows:

    original_numbers = extract_numbers(
        row["ORIGINAL_INSTRUCTION"]
    )

    english_numbers = extract_numbers(
        row["SIMPLE_ENGLISH"]
    )

    bengali_numbers = extract_numbers(
        row["SIMPLE_BENGALI"]
    )

    english_ok = original_numbers == english_numbers
    bengali_ok = original_numbers == bengali_numbers

    print(
        f"Sample {row['ID']}: "
        f"English: {'PASS' if english_ok else 'CHECK'} | "
        f"Bengali: {'PASS' if bengali_ok else 'CHECK'}"
    )

print("\nTotal samples:", len(rows))
print("Validation completed.")
