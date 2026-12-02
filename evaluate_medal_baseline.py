
import pandas as pd
import os

INPUT_FILE = "dataset/processed/medal_cleaned.csv"

OUTPUT_FILE = "dataset/processed/medal_baseline_predictions.csv"

# Load cleaned MeDAL dataset
df = pd.read_csv(INPUT_FILE, encoding="utf-8-sig")

# Check required columns
required_columns = ["ABBREVIATION", "LABEL"]

for col in required_columns:
    if col not in df.columns:
        raise ValueError(f"Missing required column: {col}")

# Remove missing values
df = df.dropna(subset=required_columns).copy()

# Normalize text for exact matching
def normalize(value):
    return " ".join(str(value).strip().casefold().split())

df["ABBREVIATION"] = df["ABBREVIATION"].astype(str).str.strip()
df["LABEL"] = df["LABEL"].astype(str).str.strip()

# Deterministic shuffle and 80/20 split
df = df.sample(frac=1, random_state=42).reset_index(drop=True)

split_index = int(len(df) * 0.80)

train_df = df.iloc[:split_index].copy()
test_df = df.iloc[split_index:].copy()

# Build abbreviation-only lookup from training data
# Most frequent label is selected for each abbreviation
lookup = {}

for abbreviation, group in train_df.groupby("ABBREVIATION"):
    labels = group["LABEL"].map(normalize)
    lookup[abbreviation] = labels.value_counts().idxmax()

# Predict test records
predictions = []

for abbreviation in test_df["ABBREVIATION"]:
    predictions.append(lookup.get(abbreviation))

test_df["PREDICTION"] = predictions

# Exact-match evaluation
test_df["EXACT_MATCH"] = [
    normalize(expected) == normalize(predicted)
    if pd.notna(predicted) else False
    for expected, predicted in zip(
        test_df["LABEL"],
        test_df["PREDICTION"]
    )
]

total = len(test_df)
covered = test_df["PREDICTION"].notna().sum()
correct = test_df["EXACT_MATCH"].sum()

accuracy = (correct / total) * 100 if total else 0
coverage = (covered / total) * 100 if total else 0
covered_accuracy = (correct / covered) * 100 if covered else 0

# Display results
print("\n========== MeDAL BASELINE EVALUATION ==========")

print("Total records:", len(df))
print("Training records:", len(train_df))
print("Testing records:", total)

print("\nPredictions made:", covered)
print("Correct predictions:", correct)
print("Incorrect or abstained:", total - correct)

print(f"\nExact Match Accuracy: {accuracy:.2f}%")
print(f"Coverage: {coverage:.2f}%")
print(f"Accuracy on covered examples: {covered_accuracy:.2f}%")

# Save predictions
os.makedirs("dataset/processed", exist_ok=True)

test_df.to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8-sig"
)

print("\nPredictions saved at:", OUTPUT_FILE)
print("\n========== EVALUATION COMPLETED ==========")
