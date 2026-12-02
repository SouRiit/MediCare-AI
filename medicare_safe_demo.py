
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
from safety_guardrail import safety_guardrail

MODEL_NAME = "Qwen/Qwen2.5-0.5B-Instruct"

print("Loading MediCare-AI...")

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    torch_dtype="auto"
)

device = "cuda" if torch.cuda.is_available() else "cpu"
model.to(device)
model.eval()

SYSTEM_PROMPT = """
You are a clinical documentation simplification assistant.

Rules:
- Only simplify or translate clinician-provided instructions.
- Never diagnose or recommend medicines.
- Never calculate or change medication doses.
- Never change route or frequency.
- Preserve every number, warning and critical fact.
- Never invent patient details or clinical facts.
- If source information is missing, ask the user to provide it.
- This assistant is not a substitute for a healthcare professional.
"""

def generate_response(user_input):

    status, guardrail_response = safety_guardrail(user_input)

    if status in ["BLOCK", "REFER", "NEED_SOURCE"]:
        return guardrail_response

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_input}
    ]

    prompt = tokenizer.apply_chat_template(
        messages,
        tokenize=False,
        add_generation_prompt=True
    )

    inputs = tokenizer(prompt, return_tensors="pt").to(device)

    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=100,
            do_sample=False
        )

    generated = outputs[0][inputs["input_ids"].shape[1]:]
    response = tokenizer.decode(
        generated,
        skip_special_tokens=True
    ).strip()

    return (
        response
        + "\n\n[Human review required before clinical use.]"
    )


print("\n========== MEDICARE-AI SAFE DEMO ==========")
print("Type 'exit' to stop.")

while True:
    user_input = input("\nEnter request: ")

    if user_input.lower().strip() == "exit":
        print("Demo closed.")
        break

    print("\nResponse:")
    print(generate_response(user_input))
