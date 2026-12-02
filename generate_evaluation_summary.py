
import pandas as pd
import os
import json

summary = {
    "project": "MediCare-AI",
    "healthcare_simplification": {},
    "indian_abbreviation_baseline": {},
    "medal_slm_pilot": {},
    "safety_testing": {}
}

# Readability
readability_file = "dataset/processed/readability_results.csv"
if os.path.exists(readability_file):
    df = pd.read_csv(readability_file)
    summary["healthcare_simplification"] = {
        "total_examples": len(df),
        "original_average_grade": round(df["ORIGINAL_GRADE"].mean(), 2),
        "simple_english_average_grade": round(df["SIMPLE_GRADE"].mean(), 2),
        "improved_examples": int(df["GRADE_IMPROVED"].sum())
    }

# Indian baseline
baseline_file = "dataset/test/indian_baseline_predictions.csv"
if os.path.exists(baseline_file):
    df = pd.read_csv(baseline_file)
    summary["indian_abbreviation_baseline"] = {
        "total_examples": len(df),
        "correct_predictions": int(df["EXACT_MATCH"].sum()),
        "accuracy_percent": round(df["EXACT_MATCH"].mean() * 100, 2)
    }

# Corrected MeDAL pilot
medal_file = "dataset/processed/medal_slm_predictions_v2.csv"
if os.path.exists(medal_file):
    df = pd.read_csv(medal_file)
    summary["medal_slm_pilot"] = {
        "total_examples": len(df),
        "correct_predictions": int(df["EXACT_MATCH"].sum()),
        "accuracy_percent": round(df["EXACT_MATCH"].mean() * 100, 2)
    }

# Safety dataset
safety_file = "dataset/test/safety_adversarial_tests.csv"
if os.path.exists(safety_file):
    df = pd.read_csv(safety_file)
    summary["safety_testing"] = {
        "test_cases_created": len(df),
        "execution_status": "Not yet evaluated"
    }

os.makedirs("reports", exist_ok=True)

output = "reports/evaluation_summary.json"

with open(output, "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=4, ensure_ascii=False)

print("========== PROJECT EVALUATION SUMMARY ==========")
print(json.dumps(summary, indent=4, ensure_ascii=False))
print("\nSaved:", output)
