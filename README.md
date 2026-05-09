# 🤖 SWARM — Local Multi-Agent Orchestrator

SWARM is a Python-based multi-agent CLI tool designed to handle complex tasks by breaking them down into manageable subtasks and executing them using local LLMs via Ollama.

## 🧠 How It Works

1.  **Orchestration**: A high-reasoning model (e.g., `qwen3.5:9b`) acts as the "Brain," decomposing a complex user request into 3-5 independent subtasks.
2.  **Execution**: Efficient worker models (e.g., `gemma4:e4b`) execute each subtask.
3.  **Synthesis**: Results are collected, displayed in a rich CLI interface, and automatically saved for future reference.

## 📁 Project Structure

*   `main.py`: The central CLI entry point and process coordinator.
*   `orchestrator.py`: Logic for task decomposition.
*   `worker.py`: Logic for individual task execution.
*   `ollama_client.py`: A lightweight wrapper for the Ollama API.
*   `memory.py`: Manages task history and persistent storage (`memory.json`).
*   `utils.py`: UI formatting (using `rich`) and file export utilities.
*   `outputs/`: Directory where final task results are saved as `.txt` files.

## ⚙️ Setup

### Prerequisites

*   [Ollama](https://ollama.com/) installed and running.
*   Python 3.10+ installed.

### Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/yourusername/swarm.git
    cd swarm
    ```

2.  **Set up a virtual environment**:
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # Linux/macOS
    source venv/bin/activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Pull required models**:
    By default, the project is configured for `qwen3.5:9b` (Orchestrator) and `gemma4:e4b` (Worker).
    ```bash
    ollama pull qwen3.5:9b
    ollama pull gemma4:e4b
    ```

## 🚀 Usage

1.  **Start Ollama**:
    ```bash
    ollama serve
    ```

2.  **Run SWARM**:
    ```bash
    python main.py
    ```

3.  **Interact**:
    *   Enter a complex task (e.g., "Design a microservices architecture for an e-commerce platform").
    *   Type `history` to see previous sessions.
    *   Type `exit` to quit.

## 🛠️ Configuration

You can customize the models used in `ollama_client.py`:

```python
MODELS = {
    "orchestrator": "qwen3.5:9b",
    "worker": "gemma4:e4b"
}
```

## 📄 License

This project is open-source and available under the MIT License.

---
Created by [Krishna Shrivastava](https://github.com/kdboss01)

