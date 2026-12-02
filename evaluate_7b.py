"""
Evaluate Qwen2.5-7B-Instruct-GGUF through a local llama.cpp server.
Start the server in a separate terminal first:
  llama-server -hf Qwen/Qwen2.5-7B-Instruct-GGUF:Q3_K_M -c 2048
This project run reported the server at http://127.0.0.1:9931.
Override with LLAMA_SERVER_URL if your server uses another port.
"""
import os
import re
import time
import requests
import pandas as pd

INPUT_FILE = "dataset/test/indian_abbreviations_100.csv"
OUTPUT_FILE = "dataset/test/indian_7b_predictions.csv"
SERVER_URL = os.getenv("LLAMA_SERVER_URL", "http://127.0.0.1:9931").rstrip("/")
CHAT_URL = SERVER_URL + "/v1/chat/completions"

def normalize(value):
    value = str(value or "").casefold().strip()
    value = re.sub(r"[^a-z0-9\s]", " ", value)
    return " ".join(value.split())

def main():
    print("========== QWEN 7B EVALUATION ==========")
    print("Server:", SERVER_URL)
    df = pd.read_csv(INPUT_FILE, encoding="utf-8-sig")
    required = {"ABBREVIATION", "CONTEXT", "MEANING"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing dataset columns: {sorted(missing)}")

    # Fail fast before running the benchmark if the server is unreachable.
    try:
        health = requests.get(SERVER_URL + "/health", timeout=5)
        health.raise_for_status()
    except Exception as exc:
        raise SystemExit(
            f"Cannot reach llama-server at {SERVER_URL}. "
            "Keep the server terminal open and check its listening URL/port. "
            f"Details: {exc}"
        )

    predictions = []
    correct = 0
    errors = 0
    total_inference = 0.0

    for i, row in df.iterrows():
        abbreviation = str(row["ABBREVIATION"])
        context = str(row["CONTEXT"])
        expected = str(row["MEANING"])
        prompt = (
            "Expand the clinical abbreviation using only the supplied context. "
            "Return only the expansion, with no explanation or medical advice.\n\n"
            f"Abbreviation: {abbreviation}\nContext: {context}"
        )
        payload = {
            "model": "Qwen2.5-7B-Instruct-GGUF",
            "messages": [
                {"role": "system", "content":
                 "You are a clinical documentation abbreviation resolution assistant. "
                 "Do not provide diagnosis, treatment, or medical advice."},
                {"role": "user", "content": prompt}
            ],
            "temperature": 0,
            "max_tokens": 60,
            "stream": False
        }

        started = time.time()
        prediction = ""
        error_message = ""
        try:
            response = requests.post(CHAT_URL, json=payload, timeout=180)
            response.raise_for_status()
            data = response.json()
            prediction = data["choices"][0]["message"]["content"].strip()
        except Exception as exc:
            error_message = str(exc)
            errors += 1
        elapsed = time.time() - started
        total_inference += elapsed

        exact = bool(prediction) and normalize(prediction) == normalize(expected)
        if exact:
            correct += 1

        predictions.append({
            "ABBREVIATION": abbreviation,
            "CONTEXT": context,
            "EXPECTED": expected,
            "PREDICTION": prediction,
            "EXACT_MATCH": exact,
            "ERROR": error_message,
            "INFERENCE_SECONDS": round(elapsed, 3)
        })
        print(f"{i+1}/{len(df)} {abbreviation}: "
              f"{'ERROR' if error_message else ('CORRECT' if exact else 'INCORRECT')}")

    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    pd.DataFrame(predictions).to_csv(OUTPUT_FILE, index=False, encoding="utf-8-sig")

    evaluated = len(df) - errors
    accuracy = (correct / len(df) * 100) if len(df) else 0
    covered_accuracy = (correct / evaluated * 100) if evaluated else 0
    print("\n========== FINAL RESULTS ==========")
    print("Total examples:", len(df))
    print("Successful model responses:", evaluated)
    print("Connection/API errors:", errors)
    print("Correct predictions:", correct)
    print(f"Exact Match Accuracy (all examples): {accuracy:.2f}%")
    print(f"Accuracy among successful responses: {covered_accuracy:.2f}%")
    print("Total inference time:", round(total_inference, 2), "seconds")
    print("Average inference time:", round(total_inference / len(df), 2) if len(df) else 0)
    print("Saved:", OUTPUT_FILE)
    if errors:
        print("WARNING: This run has API errors; do not treat it as a valid full evaluation.")

if __name__ == "__main__":
    main()
