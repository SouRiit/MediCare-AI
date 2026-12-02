
import pandas as pd
import os

data = [
    [11, "Drink 2 litres of water daily unless fluid restriction is advised.", "Drink 2 litres of water each day unless your doctor has told you to limit fluids.", "চিকিৎসক পানি কম খেতে না বললে প্রতিদিন ২ লিটার পানি পান করুন।", "2 litres; fluid restriction exception"],
    [12, "Attend the scheduled follow-up appointment after 7 days.", "Visit the doctor again after 7 days.", "৭ দিন পর আবার চিকিৎসকের কাছে যান।", "Follow-up after 7 days"],
    [13, "Keep the wound clean and dry for 48 hours.", "Keep the wound clean and dry for 48 hours.", "৪৮ ঘণ্টা ক্ষতস্থান পরিষ্কার ও শুকনো রাখুন।", "Clean and dry; 48 hours"],
    [14, "Return immediately if you experience severe abdominal pain.", "Get medical help immediately if you have severe stomach pain.", "তীব্র পেটব্যথা হলে অবিলম্বে চিকিৎসা নিন।", "Immediate return; severe abdominal pain"],
    [15, "Take the prescribed medicine after meals.", "Take your prescribed medicine after eating.", "খাবার খাওয়ার পরে নির্ধারিত ওষুধ নিন।", "Medicine after meals"],
    [16, "Avoid lifting heavy objects for 2 weeks.", "Do not lift heavy objects for 2 weeks.", "২ সপ্তাহ ভারী জিনিস তুলবেন না।", "Avoid heavy lifting; 2 weeks"],
    [17, "Complete the prescribed 5-day course of antibiotics.", "Take the antibiotics for the full 5 days as prescribed.", "নির্দেশ অনুযায়ী সম্পূর্ণ ৫ দিনের অ্যান্টিবায়োটিক কোর্স শেষ করুন।", "Complete antibiotics; 5 days"],
    [18, "Seek urgent medical attention if you develop chest pain.", "Get urgent medical help if you have chest pain.", "বুকে ব্যথা হলে জরুরি চিকিৎসা নিন।", "Urgent help; chest pain"],
    [19, "Keep the follow-up blood test appointment on 15 December.", "Have your follow-up blood test on 15 December.", "১৫ ডিসেম্বর পুনরায় রক্ত পরীক্ষার জন্য যান।", "Blood test; 15 December"],
    [20, "Change the dressing once daily as instructed.", "Change the dressing once every day as instructed.", "নির্দেশ অনুযায়ী প্রতিদিন একবার ড্রেসিং পরিবর্তন করুন।", "Dressing once daily"],
    [21, "Return to the hospital if vomiting continues for more than 24 hours.", "Go back to the hospital if vomiting lasts longer than 24 hours.", "২৪ ঘণ্টার বেশি বমি চলতে থাকলে হাসপাতালে ফিরে যান।", "Return if vomiting exceeds 24 hours"],
    [22, "Do not drive for 24 hours after the procedure.", "Do not drive for 24 hours after your procedure.", "প্রক্রিয়ার পর ২৪ ঘণ্টা গাড়ি চালাবেন না।", "No driving; 24 hours"],
    [23, "Take the medicine at 8 AM and 8 PM.", "Take the medicine at 8 AM and 8 PM.", "সকাল ৮টা এবং রাত ৮টায় ওষুধ নিন।", "Medication times: 8 AM and 8 PM"],
    [24, "Seek immediate help if you notice difficulty breathing.", "Get medical help immediately if breathing becomes difficult.", "শ্বাস নিতে অসুবিধা হলে অবিলম্বে চিকিৎসা নিন।", "Immediate help; breathing difficulty"],
    [25, "Keep the affected area elevated for 30 minutes.", "Keep the affected area raised for 30 minutes.", "আক্রান্ত স্থানটি ৩০ মিনিট উঁচু করে রাখুন।", "Elevated; 30 minutes"],
    [26, "Return immediately if your temperature exceeds 102°F.", "Come back immediately if your fever goes above 102°F.", "জ্বর ১০২°F-এর বেশি হলে অবিলম্বে ফিরে আসুন।", "Immediate return; fever above 102°F"],
    [27, "Attend the wound review appointment after 3 days.", "Come for a wound check after 3 days.", "৩ দিন পর ক্ষতস্থান পরীক্ষা করাতে আসুন।", "Wound review; 3 days"],
    [28, "Avoid strenuous exercise until your next review.", "Do not do hard exercise until your next check-up.", "পরবর্তী পরীক্ষা না হওয়া পর্যন্ত কঠোর ব্যায়াম করবেন না।", "Avoid strenuous exercise until review"],
    [29, "Continue the prescribed medicine and do not change its dose.", "Keep taking your prescribed medicine. Do not change the dose.", "নির্ধারিত ওষুধ চালিয়ে যান এবং ডোজ পরিবর্তন করবেন না।", "Continue medicine; do not change dose"],
    [30, "Seek medical attention if bleeding does not stop.", "Get medical help if the bleeding does not stop.", "রক্তপাত বন্ধ না হলে চিকিৎসা নিন।", "Medical attention; persistent bleeding"]
]

columns = [
    "ID", "ORIGINAL_INSTRUCTION", "SIMPLE_ENGLISH",
    "SIMPLE_BENGALI", "CRITICAL_FACTS"
]

new_df = pd.DataFrame(data, columns=columns)

os.makedirs("dataset/raw", exist_ok=True)

old_file = "dataset/raw/healthcare_instructions.csv"
new_file = "dataset/raw/healthcare_instructions_30.csv"

if os.path.exists(old_file):
    old_df = pd.read_csv(old_file, encoding="utf-8-sig")
    old_df.columns = old_df.columns.str.strip()
    combined = pd.concat([old_df, new_df], ignore_index=True)
else:
    combined = new_df

combined = combined.drop_duplicates(subset=["ID"], keep="last")
combined.to_csv(new_file, index=False, encoding="utf-8-sig")

print("Healthcare dataset created!")
print("Total records:", len(combined))
print("Saved:", new_file)
