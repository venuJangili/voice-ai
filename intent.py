import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

def detect_intent(text):
    prompt = f"""
    Classify the intent into:
    - create_file
    - write_code
    - summarize
    - chat

    Input: {text}
    Respond ONLY with one word.
    """

    response = requests.post(OLLAMA_URL, json={
        "model": "llama3",
        "prompt": prompt,
        "stream": False
    })

    return response.json()["response"].strip().lower()