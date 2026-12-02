
import pandas as pd
import os

INPUT_FILE = "dataset/test/indian_abbreviations_100.csv"
OUTPUT_FILE = "dataset/test/indian_baseline_predictions.csv"

# Handwritten rules: abbreviation + context clues -> prediction
RULES = {
    "OD": [
        ("once daily", "Once daily")
    ],
    "BD": [
        ("twice daily", "Twice daily")
    ],
    "TDS": [
        ("three times daily", "Three times daily")
    ],
    "QID": [
        ("four times daily", "Four times daily")
    ],
    "HS": [
        ("bedtime", "At bedtime")
    ],
    "SOS": [
        ("if required", "If necessary")
    ],
    "PRN": [
        ("as needed", "As needed")
    ],
    "STAT": [
        ("immediately", "Immediately")
    ],
    "PO": [
        ("by mouth", "By mouth")
    ],
    "IV": [
        ("intravenous", "Intravenous")
    ],
    "IM": [
        ("intramuscular", "Intramuscular")
    ],
    "SC": [
        ("subcutaneous", "Subcutaneous")
    ],
    "SL": [
        ("sublingual", "Sublingual")
    ],
    "NPO": [
        ("nil per oral", "Nil per oral")
    ],
    "BP": [
        ("blood pressure", "Blood pressure")
    ],
    "HR": [
        ("heart rate", "Heart rate")
    ],
    "PR": [
        ("pulse rate", "Pulse rate")
    ],
    "RR": [
        ("respiratory rate", "Respiratory rate")
    ],
    "SOB": [
        ("shortness of breath", "Shortness of breath")
    ],
    "DOE": [
        ("dyspnea on exertion", "Dyspnea on exertion")
    ],
    "CBC": [
        ("complete blood count", "Complete blood count")
    ],
    "Hb": [
        ("haemoglobin", "Haemoglobin")
    ],
    "CRP": [
        ("c-reactive protein", "C-reactive protein")
    ],
    "LFT": [
        ("liver", "Liver function test")
    ],
    "RFT": [
        ("kidney", "Renal function test")
    ],
    "KFT": [
        ("kidney", "Kidney function test")
    ],
    "FBS": [
        ("fast", "Fasting blood sugar")
    ],
    "RBS": [
        ("unspecified time", "Random blood sugar")
    ],
    "PPBS": [
        ("after a meal", "Postprandial blood sugar")
    ],
    "HbA1c": [
        ("average blood glucose", "Glycated haemoglobin")
    ],
    "ECG": [
        ("cardiac tracing", "Electrocardiogram")
    ],
    "CXR": [
        ("chest image", "Chest X-ray")
    ],
    "USG": [
        ("ultrasound", "Ultrasonography")
    ],
    "MRI": [
        ("magnetic-field", "Magnetic resonance imaging")
    ],
    "CT": [
        ("cross-sectional images", "Computed tomography")
    ],
    "ANC": [
        ("antenatal", "Antenatal care")
    ],
    "PNC": [
        ("after delivery", "Postnatal care")
    ],
    "LSCS": [
        ("caesarean", "Lower segment caesarean section")
    ],
    "PPH": [
        ("after childbirth", "Postpartum haemorrhage")
    ],
    "LMP": [
        ("last menstrual period", "Last menstrual period")
    ],
    "BMI": [
        ("weight with height", "Body mass index")
    ],
    "UTI": [
        ("urinary tract", "Urinary tract infection")
    ],
    "URTI": [
        ("upper airways", "Upper respiratory tract infection")
    ],
    "LRTI": [
        ("lower airways", "Lower respiratory tract infection")
    ],
    "COPD": [
        ("chronic airflow", "Chronic obstructive pulmonary disease")
    ],
    "CAD": [
        ("coronary arteries", "Coronary artery disease")
    ],
    "MI": [
        ("myocardial muscle injury", "Myocardial infarction")
    ],
    "CVA": [
        ("cerebrovascular event", "Cerebrovascular accident")
    ],
    "TIA": [
        ("brief focal neurological", "Transient ischemic attack")
    ],
    "DVT": [
        ("deep vein", "Deep vein thrombosis")
    ],
    "AKI": [
        ("sudden decline in kidney", "Acute kidney injury")
    ],
    "CKD": [
        ("persistent kidney", "Chronic kidney disease")
    ],
    "ABG": [
        ("arterial blood sample", "Arterial blood gas")
    ],
    "VBG": [
        ("venous blood sample", "Venous blood gas")
    ],
    "POD": [
        ("since an operation", "Postoperative day")
    ],
    "BPM": [
        ("heart beats in one minute", "Beats per minute")
    ],
    "GCS": [
        ("eye, verbal and motor", "Glasgow Coma Scale")
    ],
}

def normalize(value):
    return " ".join(str(value).strip().casefold().split())

def predict(abbreviation, context):
    abbreviation = str(abbreviation).strip()
    context = str(context).casefold()

    possible_rules = RULES.get(abbreviation, [])

    for keyword, meaning in possible_rules:
        if keyword in context:
            return meaning

    # No matching rule: abstain rather than guess
    return None


# Load test dataset
df = pd.read_csv(INPUT_FILE, encoding="utf-8-sig")

predictions = []

for _, row in df.iterrows():
    prediction = predict(
        row["ABBREVIATION"],
        row["CONTEXT"]
    )
    predictions.append(prediction)

df["PREDICTION"] = predictions

df["EXACT_MATCH"] = [
    normalize(expected) == normalize(predicted)
    if pd.notna(predicted) else False
    for expected, predicted in zip(df["MEANING"], df["PREDICTION"])
]

total = len(df)
covered = df["PREDICTION"].notna().sum()
correct = df["EXACT_MATCH"].sum()

accuracy = (correct / total) * 100 if total else 0
coverage = (covered / total) * 100 if total else 0
covered_accuracy = (correct / covered) * 100 if covered else 0

print("\n========== BASELINE EVALUATION ==========")
print("Total examples:", total)
print("Predictions made:", covered)
print("Correct predictions:", correct)
print("Incorrect or abstained:", total - correct)

print(f"\nExact Match Accuracy: {accuracy:.2f}%")
print(f"Coverage: {coverage:.2f}%")
print(f"Accuracy on covered examples: {covered_accuracy:.2f}%")

# Save predictions for error analysis
os.makedirs("dataset/test", exist_ok=True)
df.to_csv(OUTPUT_FILE, index=False, encoding="utf-8-sig")

print("\nPredictions saved at:", OUTPUT_FILE)
print("\n========== EVALUATION COMPLETED ==========")
