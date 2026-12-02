
import csv
import os

data = [
    ["LFT", "Blood panel ordered to assess liver enzymes and bilirubin", "Liver function test", "Laboratory"],
    ["RBS", "Blood glucose checked at an unspecified time, not tied to fasting", "Random blood sugar", "Laboratory"],
    ["FBS", "Blood glucose measured after an overnight fast", "Fasting blood sugar", "Laboratory"],
    ["PPBS", "Blood glucose measured two hours after a meal", "Postprandial blood sugar", "Laboratory"],
    ["HbA1c", "Three-month average blood glucose marker in a diabetes review", "Glycated haemoglobin", "Laboratory"],
    ["ECG", "Cardiac tracing recorded using electrodes on the chest and limbs", "Electrocardiogram", "Investigation"],
    ["CXR", "Radiology request for a frontal chest image", "Chest X-ray", "Imaging"],
    ["USG", "Imaging report describing an abdominal ultrasound examination", "Ultrasonography", "Imaging"],
    ["CT", "Radiology report describing cross-sectional images acquired with X-rays", "Computed tomography", "Imaging"],
    ["MRI", "Radiology report describing magnetic-field-based cross-sectional images", "Magnetic resonance imaging", "Imaging"],
    ["ANC", "Pregnancy clinic record for routine antenatal visits", "Antenatal care", "Obstetrics"],
    ["PNC", "Maternal follow-up visit after delivery", "Postnatal care", "Obstetrics"],
    ["LSCS", "Operative note describing delivery through abdominal and uterine incisions", "Lower segment caesarean section", "Obstetrics"],
    ["PV", "Gynaecology examination note describing an examination through the vagina", "Per vaginam", "Obstetrics"],
    ["D&C", "Gynaecology procedure note describing dilation of the cervix and removal of uterine contents", "Dilatation and curettage", "Obstetrics"],
    ["MTP", "Clinical note referring to a legally induced termination of pregnancy", "Medical termination of pregnancy", "Obstetrics"],
    ["PPH", "Delivery note documenting excessive bleeding after childbirth", "Postpartum haemorrhage", "Obstetrics"],
    ["PROM", "Obstetric note documenting rupture of membranes before labour begins", "Premature rupture of membranes", "Obstetrics"],
    ["PIH", "Antenatal note documenting hypertension arising during pregnancy", "Pregnancy-induced hypertension", "Obstetrics"],
    ["IUGR", "Ultrasound report noting fetal growth below the expected level", "Intrauterine growth restriction", "Obstetrics"],
    ["EDD", "Antenatal record field for the estimated date of childbirth", "Expected date of delivery", "Obstetrics"],
    ["LMP", "Menstrual history field recording the first day of the last menstrual period", "Last menstrual period", "Obstetrics"],
    ["G/P", "Obstetric history field summarising pregnancies and births", "Gravida and para", "Obstetrics"],
    ["BMI", "Clinic record comparing weight with height squared", "Body mass index", "Measurement"],
    ["BSA", "Clinical calculation note referring to a person's body surface area", "Body surface area", "Measurement"],
    ["UTI", "Assessment note describing infection involving the urinary tract", "Urinary tract infection", "Condition"],
    ["URTI", "Clinical note describing infection of the nose, throat or other upper airways", "Upper respiratory tract infection", "Condition"],
    ["LRTI", "Clinical note describing infection involving the lower airways or lungs", "Lower respiratory tract infection", "Condition"],
    ["COPD", "Respiratory clinic note describing chronic airflow limitation", "Chronic obstructive pulmonary disease", "Condition"],
    ["CHF", "Cardiology note describing a syndrome of impaired cardiac pumping or filling", "Congestive heart failure", "Condition"],
    ["CAD", "Cardiology report describing disease of the coronary arteries", "Coronary artery disease", "Condition"],
    ["MI", "Emergency note describing myocardial muscle injury due to reduced blood supply", "Myocardial infarction", "Condition"],
    ["CVA", "Neurology note describing an acute cerebrovascular event", "Cerebrovascular accident", "Condition"],
    ["TIA", "Neurology note describing brief focal neurological dysfunction without acute infarction", "Transient ischemic attack", "Condition"],
    ["DVT", "Leg Doppler report describing a clot in a deep vein", "Deep vein thrombosis", "Condition"],
    ["AKI", "Renal note describing a sudden decline in kidney function", "Acute kidney injury", "Condition"],
    ["CKD", "Renal clinic note describing persistent kidney damage or reduced kidney function", "Chronic kidney disease", "Condition"],
    ["UO", "Nursing chart recording the volume of urine passed over a period", "Urine output", "Nursing"],
    ["I/O", "Ward chart recording fluids taken in and fluids lost", "Intake and output", "Nursing"],
    ["IVF", "Treatment chart referring to fluids administered through a vein", "Intravenous fluids", "Treatment documentation"],
    ["NS", "IV fluid order context specifying 0.9% sodium chloride solution", "Normal saline", "Treatment documentation"],
    ["RL", "IV fluid chart context specifying a balanced electrolyte solution", "Ringer's lactate", "Treatment documentation"],
    ["D5W", "IV fluid chart context specifying 5% dextrose in water", "5% dextrose in water", "Treatment documentation"],
    ["ABG", "Blood gas report obtained from an arterial blood sample", "Arterial blood gas", "Laboratory"],
    ["VBG", "Blood gas report obtained from a venous blood sample", "Venous blood gas", "Laboratory"],
    ["KFT", "Laboratory panel requested to assess kidney function", "Kidney function test", "Laboratory"],
    ["A/G", "Laboratory report ratio comparing albumin with globulin", "Albumin-to-globulin ratio", "Laboratory"],
    ["POD", "Post-surgery progress note identifying the number of days since an operation", "Postoperative day", "Clinical documentation"],
    ["BPM", "Monitor display showing the number of heart beats in one minute", "Beats per minute", "Measurement"],
    ["GCS", "Neurological assessment documenting eye, verbal and motor responses", "Glasgow Coma Scale", "Assessment"],
]

columns = ["ABBREVIATION", "CONTEXT", "MEANING", "CATEGORY"]

print("Actual dataset count:", len(data))

assert len(data) == 50, "Expected exactly 50 examples!"
assert all(all(value for value in row) for row in data), "Missing values found!"

unique_examples = {tuple(row[:3]) for row in data}
assert len(unique_examples) == len(data), "Duplicate examples found!"

os.makedirs("dataset/test", exist_ok=True)

output_path = "dataset/test/indian_abbreviations_batch2.csv"
with open(output_path, "w", newline="", encoding="utf-8-sig") as output_file:
    writer = csv.writer(output_file)
    writer.writerow(columns)
    writer.writerows(data)

print("\nBatch 2 created successfully!")
print("Total examples:", len(data))
print("Unique examples:", len(unique_examples))
print("Saved at:", output_path)
