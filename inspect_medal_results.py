
import pandas as pd

df = pd.read_csv(
    "dataset/processed/medal_slm_predictions.csv"
)

print("Total rows:", len(df))
print("\nFirst 10 predictions:\n")

for _, row in df.head(10).iterrows():
    print("-" * 60)
    print("Abbreviation:", row["ABBREVIATION"])
    print("Context:", row["CONTEXT"])
    print("Expected:", row["EXPECTED"])
    print("Predicted:", row["PREDICTION"])
    print("Exact Match:", row["EXACT_MATCH"])
