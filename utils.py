import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

def generate_code(prompt):
    full_prompt = f"""
    Write clean Python code only. No explanation.

    Task: {prompt}
    """

    response = requests.post(OLLAMA_URL, json={
        "model": "llama3",
        "prompt": full_prompt,
        "stream": False
    })

    return response.json()["response"].strip()