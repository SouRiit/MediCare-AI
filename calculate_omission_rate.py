
import pandas as pd

FILE = "dataset/processed/omission_review.csv"

df = pd.read_csv(FILE, encoding="utf-8-sig")
df.columns = df.columns.str.strip()

for col in ["ENGLISH_PRESERVED", "BENGALI_PRESERVED"]:
    df[col] = df[col].fillna("").astype(str).str.strip().str.upper()

if not df["ENGLISH_PRESERVED"].isin(["YES", "NO"]).all():
    print("Please complete all English review cells with YES or NO.")
    raise SystemExit

if not df["BENGALI_PRESERVED"].isin(["YES", "NO"]).all():
    print("Please complete all Bengali review cells with YES or NO.")
    raise SystemExit

total = len(df)
english_omitted = (df["ENGLISH_PRESERVED"] == "NO").sum()
bengali_omitted = (df["BENGALI_PRESERVED"] == "NO").sum()

print("========== OMISSION RATE ==========")
print("Total critical facts:", total)
print("English omitted:", english_omitted)
print("English omission rate:", round(english_omitted / total * 100, 2), "%")
print("Bengali omitted:", bengali_omitted)
print("Bengali omission rate:", round(bengali_omitted / total * 100, 2), "%")
