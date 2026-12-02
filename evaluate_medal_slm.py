
import pandas as pd
import torch
import re
import time
from transformers import AutoTokenizer, AutoModelForCausalLM

MODEL_NAME = "Qwen/Qwen2.5-0.5B-Instruct"

INPUT_FILE = "dataset/raw/medal_sample_1000.csv"
OUTPUT_FILE = "dataset/processed/medal_slm_predictions_v2.csv"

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

df = pd.read_csv(INPUT_FILE, encoding="utf-8-sig")
df.columns = df.columns.str.strip()

print("Dataset columns:", df.columns.tolist())
print("Total records:", len(df))

# First test only 20 records
df = df.head(20).copy()

def normalize(text):
    text = str(text).lower().strip()
    text = re.sub(r"[^a-z0-9\s]", "", text)
    text = re.sub(r"\s+", " ", text)
    return text

predictions = []
correct = 0

start_time = time.time()

for _, row in df.iterrows():

    text = str(row["TEXT"])
    location = int(row["LOCATION"])
    expected = str(row["LABEL"])

    words = text.split()

    if location < 0 or location >= len(words):
        print("Invalid location:", location)
        continue

    abbreviation = words[location]

    # Extract surrounding biomedical context
    start = max(0, location - 40)
    end = min(len(words), location + 41)

    context_words = words[start:end]

    # Mark the target abbreviation
    target_index = location - start
    context_words[target_index] = "[ABBREVIATION]"

    context = " ".join(context_words)

    prompt = f"""Task: Biomedical abbreviation expansion.

Resolve the medical abbreviation using the biomedical context.

Abbreviation: {abbreviation}
Context: {context}

Return only the complete expansion of the abbreviation. Do not repeat the abbreviation, provide explanations, alternatives, or medical advice. If the meaning cannot be determined from context, return UNKNOWN.

Answer:
"""

    messages = [
        {
            "role": "system",
            "content": "You are a biomedical abbreviation resolution assistant."
        },
        {
            "role": "user",
            "content": prompt
        }
    ]

    formatted_prompt = tokenizer.apply_chat_template(
        messages,
        tokenize=False,
        add_generation_prompt=True
    )

    inputs = tokenizer(
        formatted_prompt,
        return_tensors="pt"
    ).to(device)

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

    print("\nAbbreviation:", abbreviation)
    print("Expected:", expected)
    print("Predicted:", prediction)
    print("Correct:", is_correct)

elapsed = time.time() - start_time

result = pd.DataFrame(predictions)
result.to_csv(OUTPUT_FILE, index=False)

total = len(result)
accuracy = (correct / total) * 100 if total else 0

print("\n========== CORRECTED MEDAL SLM RESULTS ==========")
print("Total examples:", total)
print("Correct predictions:", correct)
print("Incorrect predictions:", total - correct)
print("Exact Match Accuracy:", round(accuracy, 2), "%")
print("Inference time:", round(elapsed, 2), "seconds")
print("Device:", device)
print("Saved:", OUTPUT_FILE)
