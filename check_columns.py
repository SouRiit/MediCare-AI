
import pandas as pd

file_path = "dataset/test/indian_abbreviations_100.csv"

df = pd.read_csv(file_path, encoding="utf-8-sig")

print("\nActual CSV Column Names:")
print(df.columns.tolist())

print("\nFirst 5 Rows:")
print(df.head().to_string())
