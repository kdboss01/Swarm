from ollama_client import ask

SYSTEM_PROMPT = """You are an efficient AI worker agent.
You will receive a specific subtask. Execute it thoroughly and concisely.
Be direct. Provide practical, usable output. No fluff."""

def execute_task(subtask: str, context: str = "") -> dict:
    prompt = subtask
    if context:
        prompt = f"Context: {context}\n\nTask: {subtask}"

    result = ask("worker", prompt, SYSTEM_PROMPT)
    return {
        "subtask": subtask,
        "result": result
    }