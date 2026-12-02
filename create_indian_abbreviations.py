
import csv
import os

data = [
    # Medication shorthand
    ["OD", "Medication frequency documented as once daily", "Once daily", "Dosing"],
    ["BD", "Medication frequency documented as twice daily", "Twice daily", "Dosing"],
    ["TDS", "Medication frequency documented as three times daily", "Three times daily", "Dosing"],
    ["QID", "Medication frequency documented as four times daily", "Four times daily", "Dosing"],
    ["HS", "Medication instruction refers to bedtime", "At bedtime", "Dosing"],
    ["SOS", "Medication instruction says use if required", "If required", "Dosing"],
    ["PRN", "Medication is documented for use when needed", "As needed", "Dosing"],
    ["STAT", "Clinical order is marked for immediate attention", "Immediately", "Dosing"],
    ["PO", "Medicine administration is documented by mouth", "By mouth (oral)", "Route"],
    ["IV", "Fluid administration is documented through a vein", "Intravenous", "Route"],
    ["IM", "Injection administration is documented into muscle", "Intramuscular", "Route"],
    ["SC", "Injection administration is documented under the skin", "Subcutaneous", "Route"],
    ["SL", "Medicine is documented for placement under the tongue", "Sublingual", "Route"],
    ["NPO", "Patient is instructed to take nothing by mouth", "Nil per oral", "Instruction"],
    ["TOP", "Medicine administration is documented on the skin", "Topical", "Route"],

    # Clinical observations
    ["BP", "Nurse records the patient's blood pressure", "Blood pressure", "Clinical"],
    ["HR", "Monitor records the patient's heart rate", "Heart rate", "Clinical"],
    ["PR", "Clinical chart records the patient's pulse rate", "Pulse rate", "Clinical"],
    ["RR", "Nurse records the patient's respiratory rate", "Respiratory rate", "Clinical"],
    ["SpO2", "Pulse oximeter records oxygen saturation", "Peripheral oxygen saturation", "Clinical"],
    ["SOB", "Patient reports difficulty breathing", "Shortness of breath", "Symptom"],
    ["DOE", "Patient reports breathlessness during exertion", "Dyspnea on exertion", "Symptom"],
    ["CP", "Patient reports chest discomfort in the clinical note", "Chest pain", "Symptom"],
    ["LOC", "Clinical note describes a change in consciousness", "Level of consciousness", "Clinical"],
    ["GCS", "Doctor records a neurological consciousness score", "Glasgow Coma Scale", "Clinical"],

    # Medical history and examination
    ["PMH", "Doctor reviews the patient's previous medical conditions", "Past medical history", "History"],
    ["PSH", "Doctor reviews the patient's previous operations", "Past surgical history", "History"],
    ["FH", "Clinical note records diseases in the family", "Family history", "History"],
    ["SH", "Clinical note records lifestyle and social background", "Social history", "History"],
    ["ROS", "Doctor reviews symptoms across body systems", "Review of systems", "Examination"],
    ["PE", "Doctor performs a general physical examination", "Physical examination", "Examination"],
    ["PT", "Coagulation laboratory report records PT", "Prothrombin time", "Laboratory"],
    ["F/U", "Patient is asked to attend a later review visit", "Follow-up", "Clinical"],

    # Departments and healthcare settings
    ["OPD", "Patient attends a hospital outpatient clinic", "Outpatient department", "Department"],
    ["IPD", "Patient is admitted for inpatient hospital care", "Inpatient department", "Department"],
    ["ER", "Patient arrives at the emergency room", "Emergency room", "Department"],
    ["ICU", "Patient receives intensive monitoring and care", "Intensive care unit", "Department"],
    ["HDU", "Patient receives high-dependency monitoring", "High dependency unit", "Department"],
    ["OT", "Patient is prepared for a surgical procedure", "Operation theatre", "Department"],
    ["NICU", "Newborn receives specialized intensive care", "Neonatal intensive care unit", "Department"],
    ["PICU", "Child receives specialized intensive care", "Paediatric intensive care unit", "Department"],

    # Laboratory tests
    ["CBC", "Laboratory report includes blood cell counts", "Complete blood count", "Laboratory"],
    ["Hb", "Blood report records haemoglobin level", "Haemoglobin", "Laboratory"],
    ["TLC", "Blood report records total leukocyte count", "Total leukocyte count", "Laboratory"],
    ["DLC", "Blood report records different types of leukocytes", "Differential leukocyte count", "Laboratory"],
    ["ESR", "Laboratory report records erythrocyte sedimentation", "Erythrocyte sedimentation rate", "Laboratory"],
    ["CRP", "Laboratory report measures an inflammatory marker", "C-reactive protein", "Laboratory"],
    ["RBS", "Blood glucose is measured at a random time", "Random blood sugar", "Laboratory"],
    ["FBS", "Blood glucose is measured after fasting", "Fasting blood sugar", "Laboratory"],
    ["PPBS", "Blood glucose is measured after a meal", "Postprandial blood sugar", "Laboratory"],
]

columns = [
    "ABBREVIATION",
    "CONTEXT",
    "MEANING",
    "CATEGORY"
]

# Check dataset quality
print("Actual dataset count:", len(data))
assert len(data) == 50, "Expected exactly 50 examples!"
assert all(all(value is not None for value in row) for row in data), "Missing values found!"

unique_examples = {(row[0], row[1], row[2]) for row in data}
assert len(unique_examples) == len(data), "Duplicate examples found!"

# Save dataset
os.makedirs("dataset/test", exist_ok=True)

output_file = "dataset/test/indian_abbreviations_batch1.csv"

with open(output_file, "w", newline="", encoding="utf-8-sig") as output:
    writer = csv.writer(output)
    writer.writerow(columns)
    writer.writerows(data)

print("Indian abbreviation dataset created!")
print("Total examples:", len(data))
print("Unique context-meaning examples:",
      len(unique_examples))
print("\nCategory distribution:")
category_counts = {}
for row in data:
    category_counts[row[3]] = category_counts.get(row[3], 0) + 1
for category, count in sorted(category_counts.items(), key=lambda item: (-item[1], item[0])):
    print(f"{category}    {count}")
print("\nFirst 10 records:")
print("  ".join(columns))
for row in data[:10]:
    print("  ".join(row))
print("\nSaved at:", output_file)

print("\nNote: Clinical review is required before final submission.")
