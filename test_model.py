
from gpt4all import GPT4All

print("Loading Qwen 1.5B model...")

model = GPT4All(
    model_name="Qwen2.5-1.5B-Instruct-Q4_K_M.gguf",
    model_path=r"C:\Users\Akshya\Downloads",
    allow_download=False,
    device="cpu"
)

print("Model loaded successfully!")

response = model.generate(
    "What is Artificial Intelligence?",
    max_tokens=100
)

print("\nResponse:")
print(response)
