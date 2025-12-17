# brew install ollama   # macOS
# ollama run llama3

# Ollama runs models locally, on your machine.

import requests

resp = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "llama3",
        "prompt": "Write a haiku about recursion in programming."
    }
)

print(resp.json()["response"])
