import json
import os
from datetime import datetime

MEMORY_FILE = "memory.json"

def load_memory() -> list:
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r") as f:
            return json.load(f)
    return []

def save_to_memory(task: str, results: list):
    memory = load_memory()
    entry = {
        "timestamp": datetime.now().isoformat(),
        "task": task,
        "subtasks": len(results),
        "results": results
    }
    memory.append(entry)
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=2)

def show_history():
    memory = load_memory()
    if not memory:
        print("No history yet.")
        return
    for i, entry in enumerate(memory):
        print(f"\n[{i+1}] {entry['timestamp']}")
        print(f"     Task: {entry['task']}")
        print(f"     Subtasks: {entry['subtasks']}")