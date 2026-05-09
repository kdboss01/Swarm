import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"

MODELS = {
    "orchestrator": "qwen3.5:9b",   # Task decomposition
    "worker":       "gemma4:e4b"     # Task execution
}

def ask(model_key: str, prompt: str, system: str = "") -> str:
    model = MODELS.get(model_key, model_key)
    print(f"DEBUG: model={repr(model)} url={OLLAMA_URL}")
    payload = {
        "model": model,
        "prompt": prompt,
        "system": system,
        "stream": False
    }
    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=600)
        response.raise_for_status()
        return response.json().get("response", "").strip()
    except requests.exceptions.ConnectionError:
        return "[ERROR] Ollama is not running. Start it with: ollama serve"
    except Exception as e:
        return f"[ERROR] {str(e)}"