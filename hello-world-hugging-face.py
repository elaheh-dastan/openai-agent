from huggingface_hub import InferenceClient

client = InferenceClient(model="mistralai/Mistral-7B-Instruct-v0.2")

print(client.text_generation(
    "Write a haiku about recursion in programming.",
    max_new_tokens=50
))
