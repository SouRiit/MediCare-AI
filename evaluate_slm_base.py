
import pandas as pd
import torch
import re
import time
from transformers import AutoTokenizer, AutoModelForCausalLM

MODEL_NAME = "Qwen/Qwen2.5-0.5B-Instruct"

INPUT_FILE = "dataset/test/indian_abbreviations_100.csv"
OUTPUT_FILE = "dataset/test/indian_slm_predictions.csv"

print("Loading Qwen model...")

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    torch_dtype="auto"
)

device = "cuda" if torch.cuda.is_available() else "cpu"
model.to(device)
model.eval()

print("Model loaded on:", device)

df = pd.read_csv(INPUT_FILE)
print("CSV Columns:", df.columns.tolist())
print(df.head(3))

# First test only 5 examples
# Evaluate the complete 100-example dataset
df = df.copy()

def normalize(text):
    text = str(text).lower().strip()
    text = re.sub(r"[^a-z0-9\s]", "", text)
    text = re.sub(r"\s+", " ", text)
    return text

predictions = []
correct = 0
start_time = time.time()

for index, row in df.iterrows():

    abbreviation = row["ABBREVIATION"]
    context = row["CONTEXT"]
    expected = row["MEANING"]

    prompt = f"""
Expand the following medical abbreviation using its context.

Abbreviation: {abbreviation}
Context: {context}

Return only the correct expansion.
Do not provide medical advice.
"""

    messages = [
        {
            "role": "system",
            "content": "You are a medical documentation abbreviation expansion assistant."
        },
        {
            "role": "user",
            "content": prompt
        }
    ]

    text = tokenizer.apply_chat_template(
        messages,
        tokenize=False,
        add_generation_prompt=True
    )

    inputs = tokenizer(text, return_tensors="pt").to(device)

    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=50,
            do_sample=False
        )

    generated = outputs[0][inputs["input_ids"].shape[1]:]
    prediction = tokenizer.decode(
        generated,
        skip_special_tokens=True
    ).strip()

    is_correct = normalize(prediction) == normalize(expected)

    if is_correct:
        correct += 1

    predictions.append({
        "ABBREVIATION": abbreviation,
        "CONTEXT": context,
        "EXPECTED": expected,
        "PREDICTION": prediction,
        "EXACT_MATCH": is_correct
    })

    print(f"\nExample {len(predictions)}")
    print("Abbreviation:", abbreviation)
    print("Expected:", expected)
    print("Predicted:", prediction)
    print("Correct:", is_correct)

elapsed = time.time() - start_time

result = pd.DataFrame(predictions)
result.to_csv(OUTPUT_FILE, index=False)

accuracy = (correct / len(df)) * 100 if len(df) else 0

print("\n========== SLM BASELINE RESULTS ==========")
print("Total examples:", len(df))
print("Correct:", correct)
print("Exact Match Accuracy:", round(accuracy, 2), "%")
print("Total inference time:", round(elapsed, 2), "seconds")
print("Device:", device)
print("Saved:", OUTPUT_FILE)
