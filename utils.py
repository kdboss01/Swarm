import os
from datetime import datetime
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()

def print_banner():
    console.print(Panel.fit(
        "[bold cyan]🤖 SWARM[/bold cyan] — Local Multi-Agent Orchestrator\n"
        "[dim]Qwen3.5:9b (Orchestrator) + Gemma4:e4b (Workers)[/dim]",
        border_style="cyan"
    ))

def print_subtasks(subtasks: list):
    table = Table(title="📋 Subtasks", border_style="blue")
    table.add_column("#", style="dim", width=4)
    table.add_column("Subtask", style="white")
    for i, task in enumerate(subtasks, 1):
        table.add_row(str(i), task)
    console.print(table)

def print_result(index: int, subtask: str, result: str):
    console.print(Panel(
        f"[bold yellow]{subtask}[/bold yellow]\n\n{result}",
        title=f"[green]✅ Worker {index} Done[/green]",
        border_style="green"
    ))

def save_output(task: str, results: list) -> str:
    os.makedirs("outputs", exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"outputs/result_{timestamp}.txt"

    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"TASK: {task}\n")
        f.write(f"DATE: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("="*60 + "\n\n")
        for i, r in enumerate(results, 1):
            f.write(f"[{i}] SUBTASK: {r['subtask']}\n")
            f.write("-"*40 + "\n")
            f.write(r['result'] + "\n\n")

    return filename