
import pandas as pd

path = "dataset/test/indian_baseline_predictions.csv"

df = pd.read_csv(path, encoding="utf-8-sig")

errors = df[df["EXACT_MATCH"] == False].copy()

print("========== ERROR ANALYSIS ==========")
print("Total errors / abstentions:", len(errors))

print("\nError breakdown:")
print(
    errors["PREDICTION"]
    .isna()
    .value_counts()
    .rename(index={True: "Abstained", False: "Wrong prediction"})
)

print("\nDetailed errors:")
for _, row in errors.iterrows():
    print("\nAbbreviation:", row["ABBREVIATION"])
    print("Context:", row["CONTEXT"])
    print("Expected:", row["MEANING"])
    print("Predicted:", row["PREDICTION"])

errors.to_csv(
    "dataset/test/indian_baseline_errors.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nErrors saved at:")
print("dataset/test/indian_baseline_errors.csv")
