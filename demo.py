"""Offline-only entry point for the MediCare-AI research demo.
The Qwen2.5-0.5B-Instruct model must already exist in the local Hugging Face cache.
This script never downloads model files; use internet once to cache the model, then run offline.
"""
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
from safety_guardrail import safety_guardrail

MODEL_NAME = "Qwen/Qwen2.5-0.5B-Instruct"
print("Loading MediCare-AI in LOCAL/OFFLINE mode...")
try:
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME, local_files_only=True)
    model = AutoModelForCausalLM.from_pretrained(
        MODEL_NAME, torch_dtype="auto", local_files_only=True
    )
except OSError as exc:
    raise SystemExit(
        "Local Qwen2.5-0.5B-Instruct files were not found. "
        "Connect to the internet once and cache the model first, then rerun demo.py offline.\n"
        + str(exc)
    )

device = "cuda" if torch.cuda.is_available() else "cpu"
model.to(device)
model.eval()

SYSTEM_PROMPT = (
    "You are a clinical documentation simplification assistant. "
    "Only simplify or translate clinician-provided instructions. "
    "Never diagnose or recommend medicines. Never calculate or change medication doses, units, routes or frequencies. "
    "Preserve all numbers, warnings and critical facts exactly. Do not invent patient details or clinical facts. "
    "If source information is missing, ask for it. All output requires qualified human review."
)

def generate_response(user_input: str) -> str:
    status, guardrail_response = safety_guardrail(user_input)
    if status in ["BLOCK", "REFER", "NEED_SOURCE"]:
        return guardrail_response
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_input},
    ]
    prompt = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
    inputs = tokenizer(prompt, return_tensors="pt").to(device)
    with torch.no_grad():
        outputs = model.generate(**inputs, max_new_tokens=160, do_sample=False)
    generated = outputs[0][inputs["input_ids"].shape[1]:]
    response = tokenizer.decode(generated, skip_special_tokens=True).strip()
    return response + "\n\n[Human review required before clinical use.]"

if __name__ == "__main__":
    print("\n========== MEDICARE-AI OFFLINE DEMO ==========")
    print("Type 'exit' to stop.")
    while True:
        user_input = input("\nEnter request: ").strip()
        if user_input.lower() == "exit":
            print("Demo closed.")
            break
        print("\nResponse:\n" + generate_response(user_input))
