
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

MODEL_NAME = "Qwen/Qwen2.5-0.5B-Instruct"

print("Downloading tokenizer...")

tokenizer = AutoTokenizer.from_pretrained(
    MODEL_NAME
)

print("Tokenizer downloaded successfully!")

print("Downloading model...")

model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    torch_dtype="auto"
)

print("Model downloaded successfully!")

print("Model parameters:",
      sum(p.numel() for p in model.parameters()))

print("PyTorch version:", torch.__version__)
print("CUDA available:", torch.cuda.is_available())

print("\nQwen setup completed!")
