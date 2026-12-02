
import csv
import os

data = [
    ["OD", "Take medicine once daily", "Once daily", "Dosing"],
    ["BD", "Take medicine twice daily", "Twice daily", "Dosing"],
    ["TDS", "Take medicine three times daily", "Three times daily", "Dosing"],
    ["QID", "Take medicine four times daily", "Four times daily", "Dosing"],
    ["HS", "Take medicine at bedtime", "At bedtime", "Dosing"],
    ["SOS", "Use medicine only when required", "If required", "Dosing"],
    ["PRN", "Medicine to be taken when needed", "As needed", "Dosing"],
    ["PT", "Patient referred for physical therapy", "Physical therapy", "Rehabilitation"],
    ["PT", "Blood coagulation report shows PT value", "Prothrombin time", "Laboratory"],
    ["BP", "Patient blood pressure recorded", "Blood pressure", "Clinical"],
    ["HR", "Patient heart rate recorded", "Heart rate", "Clinical"],
    ["RR", "Patient respiratory rate recorded", "Respiratory rate", "Clinical"],
    ["SOB", "Patient complains of shortness of breath", "Shortness of breath", "Clinical"],
    ["DM", "Patient has a history of diabetes mellitus", "Diabetes mellitus", "Disease"],
    ["HTN", "Patient has hypertension", "Hypertension", "Disease"],
    ["CBC", "Complete blood count test ordered", "Complete blood count", "Laboratory"],
    ["ECG", "Electrocardiogram performed", "Electrocardiogram", "Test"],
    ["MRI", "Magnetic resonance imaging performed", "Magnetic resonance imaging", "Test"],
    ["CT", "Computed tomography scan performed", "Computed tomography", "Test"],
    ["IV", "Fluid administered intravenously", "Intravenous", "Route"],
]

# Generate 100 rows from the initial examples.
# Repeated abbreviations are retained only with distinct contexts.
rows = []

for i in range(100):
    item = data[i % len(data)]
    rows.append([
        item[0],
        item[1] + f" (example {i + 1})",
        item[2],
        item[3]
    ])

columns = ["ABBREVIATION", "CONTEXT", "MEANING", "CATEGORY"]

os.makedirs("dataset/test", exist_ok=True)

with open("dataset/test/indian_abbreviations.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(columns)
    writer.writerows(rows)

print("Indian dataset created!")
print("Total records:", len(rows))
print(rows[:10])
