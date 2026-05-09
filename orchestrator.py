from ollama_client import ask
import json

SYSTEM_PROMPT = """You are an AI orchestrator with strong reasoning ability.
Your job is to break down a complex task into 3-5 clear, independent subtasks.
Each subtask must be self-contained and executable on its own.
Respond ONLY with a valid JSON array of subtask strings.
No explanation. No markdown. No extra text.
Example: ["subtask 1", "subtask 2", "subtask 3"]"""

def decompose_task(task: str) -> list[str]:
    prompt = f"Break this task into 3-5 independent subtasks:\n\n{task}"
    response = ask("orchestrator", prompt, SYSTEM_PROMPT)

    try:
        # Strip accidental markdown fences (Qwen sometimes adds them)
        clean = response.strip()
        for fence in ["```json", "```"]:
            clean = clean.strip(fence)
        clean = clean.strip()

        # Handle <think>...</think> tags (Qwen3.5 thinking mode)
        if "<think>" in clean:
            clean = clean.split("</think>")[-1].strip()

        subtasks = json.loads(clean)
        if isinstance(subtasks, list):
            return [str(s).strip() for s in subtasks if str(s).strip()]
    except json.JSONDecodeError:
        pass

    # Fallback: split by newlines if JSON fails
    lines = [l.strip("- •123456789.) ").strip()
             for l in response.split("\n") if l.strip()]
    return [l for l in lines if len(l) > 5][:5]