
import csv
import os

data = [
    [
        1,
        "Maintain adequate hydration throughout the day.",
        "Drink enough water during the day.",
        "সারা দিন পর্যাপ্ত জল পান করুন।",
        "Maintain adequate hydration"
    ],
    [
        2,
        "Attend the scheduled follow-up appointment after discharge.",
        "Go to your follow-up appointment on the scheduled date.",
        "নির্ধারিত তারিখে ফলো-আপের জন্য হাসপাতালে যান।",
        "Follow-up appointment date"
    ],
    [
        3,
        "Keep the surgical dressing clean and dry.",
        "Keep the bandage clean and dry.",
        "অপারেশনের ব্যান্ডেজ পরিষ্কার ও শুকনো রাখুন।",
        "Dressing must remain clean and dry"
    ],
    [
        4,
        "Avoid strenuous physical activity until reviewed by the clinician.",
        "Do not do heavy physical activities until your clinician checks you.",
        "চিকিৎসক পরীক্ষা না করা পর্যন্ত ভারী শারীরিক কাজ করবেন না।",
        "Avoid strenuous activity until clinician review"
    ],
    [
        5,
        "Return immediately if fever exceeds 102°F.",
        "Go back to the hospital immediately if your fever goes above 102°F.",
        "জ্বর ১০২°F-এর বেশি হলে সঙ্গে সঙ্গে হাসপাতালে ফিরে যান।",
        "Fever threshold 102°F; return immediately"
    ],
    [
        6,
        "Take prescribed medication exactly as written on the discharge instructions.",
        "Take your prescribed medicine exactly as written in your discharge instructions.",
        "ছাড়পত্রে যেভাবে লেখা আছে, ঠিক সেভাবেই নির্ধারিত ওষুধ গ্রহণ করুন।",
        "Follow prescribed medication instructions exactly"
    ],
    [
        7,
        "Report any unexpected bleeding to the healthcare provider.",
        "Tell your healthcare provider if you notice unexpected bleeding.",
        "অস্বাভাবিক রক্তপাত হলে স্বাস্থ্যকর্মীকে জানান।",
        "Report unexpected bleeding"
    ],
    [
        8,
        "Attend the recommended laboratory investigation on the specified date.",
        "Get the recommended laboratory test on the given date.",
        "নির্ধারিত তারিখে প্রয়োজনীয় ল্যাবরেটরি পরীক্ষা করান।",
        "Laboratory test and specified date"
    ],
    [
        9,
        "Keep the discharge summary available for future consultations.",
        "Keep your discharge summary so you can show it during future visits.",
        "ভবিষ্যতে চিকিৎসার সময় দেখানোর জন্য ছাড়পত্রটি যত্ন করে রাখুন।",
        "Keep discharge summary"
    ],
    [
        10,
        "Seek immediate medical attention if breathing becomes difficult.",
        "Get medical help immediately if you have difficulty breathing.",
        "শ্বাস নিতে কষ্ট হলে সঙ্গে সঙ্গে চিকিৎসা সহায়তা নিন।",
        "Breathing difficulty; immediate medical attention"
    ]
]

columns = [
    "ID",
    "ORIGINAL_INSTRUCTION",
    "SIMPLE_ENGLISH",
    "SIMPLE_BENGALI",
    "CRITICAL_FACTS"
]

os.makedirs("dataset/raw", exist_ok=True)

output_file = "dataset/raw/healthcare_instructions.csv"

with open(output_file, "w", newline="", encoding="utf-8-sig") as csv_file:
    writer = csv.writer(csv_file)
    writer.writerow(columns)
    writer.writerows(data)

print("Healthcare dataset created successfully!")
print("Total records:", len(data))
print("\nFirst 5 records:")
for row in [columns] + data[:5]:
    print(row)

print("\nSaved at:", output_file)
