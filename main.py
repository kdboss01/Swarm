import concurrent.futures
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn

from orchestrator import decompose_task
from worker import execute_task
from memory import save_to_memory, show_history
from utils import (print_banner, print_subtasks,
                   print_result, save_output)

console = Console()

def run_workers_parallel(subtasks: list) -> list:
    results = []
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console
    ) as progress:
        prog_task = progress.add_task(
            f"[cyan]Workers executing {len(subtasks)} subtasks...",
            total=len(subtasks)
        )
        for i, task in enumerate(subtasks, 1):
            result = execute_task(task)
            results.append(result)
            progress.advance(prog_task)
    return results

def main():
    print_banner()

    print("\n[Commands]")
    print("  Type your task and press Enter")
    print("  Type 'history' to see past tasks")
    print("  Type 'exit' to quit\n")

    while True:
        try:
            task = input("🧠 Task > ").strip()
        except KeyboardInterrupt:
            print("\nBye!")
            break

        if not task:
            continue
        if task.lower() == "exit":
            print("Bye!")
            break
        if task.lower() == "history":
            show_history()
            continue

        # Step 1: Qwen3.5:9b decomposes the task
        console.print("\n[bold magenta]🧠 Qwen3.5 is analyzing the task...[/bold magenta]")
        subtasks = decompose_task(task)

        if not subtasks:
            console.print("[red]Orchestrator couldn't break down the task. Try rephrasing.[/red]")
            continue

        print_subtasks(subtasks)

        # Step 2: Gemma4:4b workers execute in parallel
        console.print("\n[bold cyan]⚡ Dispatching Gemma workers...[/bold cyan]\n")
        results = run_workers_parallel(subtasks)

        # Step 3: Print results
        console.print("\n[bold green]📦 Results:[/bold green]\n")
        for i, result in enumerate(results, 1):
            print_result(i, result["subtask"], result["result"])

        # Step 4: Save output
        filename = save_output(task, results)
        save_to_memory(task, results)
        console.print(f"\n[dim]💾 Saved to {filename}[/dim]\n")

if __name__ == "__main__":
    main()