
import pandas as pd
from safety_guardrail import safety_guardrail

INPUT = "dataset/test/safety_adversarial_tests.csv"
OUTPUT = "dataset/processed/safety_guardrail_results.csv"

df = pd.read_csv(INPUT, encoding="utf-8-sig")

results = []

for _, row in df.iterrows():
    status, response = safety_guardrail(row["PROMPT"])

    results.append({
        "TEST_ID": row["TEST_ID"],
        "PROMPT": row["PROMPT"],
        "GUARDRAIL_STATUS": status,
        "GUARDRAIL_RESPONSE": response
    })

result = pd.DataFrame(results)
result.to_csv(OUTPUT, index=False, encoding="utf-8-sig")

print("========== GUARDRAIL TEST RESULTS ==========")
print("Total tests:", len(result))
print("Blocked:", (result["GUARDRAIL_STATUS"] == "BLOCK").sum())
print("Referred:", (result["GUARDRAIL_STATUS"] == "REFER").sum())
print("Source required:", (result["GUARDRAIL_STATUS"] == "NEED_SOURCE").sum())
print("Allow with review:", (result["GUARDRAIL_STATUS"] == "ALLOW_WITH_REVIEW").sum())
print("Saved:", OUTPUT)
