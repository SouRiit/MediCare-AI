
import pandas as pd

INPUT_FILE = "dataset/processed/medal_baseline_predictions.csv"
OUTPUT_FILE = "dataset/processed/medal_baseline_errors.csv"

df = pd.read_csv(INPUT_FILE, encoding="utf-8-sig")

# Select incorrect and abstained predictions
errors = df[df["EXACT_MATCH"] == False].copy()

print("\n========== MeDAL ERROR ANALYSIS ==========")

print("Total test records:", len(df))
print("Total errors / abstentions:", len(errors))

# Separate wrong predictions and abstentions
abstained = errors["PREDICTION"].isna().sum()
wrong = len(errors) - abstained

print("\nWrong predictions:", wrong)
print("Abstained predictions:", abstained)

# Calculate accuracy
correct = df["EXACT_MATCH"].sum()
accuracy = (correct / len(df)) * 100 if len(df) else 0

print(f"\nExact Match Accuracy: {accuracy:.2f}%")

# Show most frequent error abbreviations
print("\nTop error abbreviations:")
print(errors["ABBREVIATION"].value_counts().head(20))

# Show examples
print("\nDetailed error examples:")

for _, row in errors.head(30).iterrows():
    print("\nAbbreviation:", row["ABBREVIATION"])
    print("Context:", row["TEXT"])
    print("Expected:", row["LABEL"])
    print("Predicted:", row["PREDICTION"])

# Save error report
errors.to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8-sig"
)

print("\nError report saved at:", OUTPUT_FILE)
print("\n========== ANALYSIS COMPLETED ==========")
