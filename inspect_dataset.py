import csv
import os

file_path = "dataset/raw/medal_sample_1000.csv"

if not os.path.exists(file_path):
    print("Dataset file not found!")
else:
    with open(file_path, newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        columns = reader.fieldnames or []
        rows = list(reader)

    print("\nDataset loaded successfully!")

    print("\nDataset Shape:")
    print((len(rows), len(columns)))

    print("\nColumn Names:")
    print(columns)

    print("\nFirst 5 Rows:")
    for row in rows[:5]:
        print(row)

    print("\nMissing Values:")
    for column in columns:
        missing_count = sum(not row.get(column) for row in rows)
        print(f"{column}    {missing_count}")