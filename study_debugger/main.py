from __future__ import annotations

import argparse
import sys
from pathlib import Path

from rich.console import Console
from rich.panel import Panel
from rich.text import Text

from study_debugger import claude_client, logger
from study_debugger.prompts import VALID_MODES

console = Console()


def _print_answer(answer, metadata: dict) -> None:
    def section(title: str, body: str | list[str]) -> None:
        if not body:
            return
        if isinstance(body, list):
            body = "\n".join(f"  • {item}" for item in body)
        console.print(f"\n[bold cyan]{title}[/bold cyan]")
        console.print(body)

    console.print(Panel(
        Text(answer.stuck_point, style="bold yellow"),
        title="[bold]Stuck Point[/bold]",
        border_style="yellow",
    ))
    section("Prerequisites", answer.prerequisites)
    section("Intuition", answer.intuition)
    section("Formal Explanation", answer.formal_explanation)
    section("Tiny Example", answer.tiny_example)
    section("Common Mistakes", answer.common_mistakes)
    section("Check Your Understanding", answer.check_question)
    section("Next Step", answer.next_step)

    console.print(
        f"\n[dim]model={metadata['model']}  "
        f"tokens={metadata['input_tokens']}+{metadata['output_tokens']}  "
        f"latency={metadata['latency_ms']}ms[/dim]"
    )


def main() -> None:
    parser = argparse.ArgumentParser(prog="study_debugger", description="Study Debugger")
    sub = parser.add_subparsers(dest="command")

    ask_parser = sub.add_parser("ask", help="Ask a study question")
    ask_parser.add_argument("question", help="Your question or concept to debug")
    ask_parser.add_argument(
        "--mode",
        choices=VALID_MODES,
        default="general",
        help="Learning mode (default: general)",
    )
    ask_parser.add_argument(
        "--file",
        type=Path,
        help="Optional file (code/notes) to append to the question",
    )

    args = parser.parse_args()

    if args.command != "ask":
        parser.print_help()
        sys.exit(1)

    question = args.question
    if args.file:
        content = args.file.read_text(encoding="utf-8")
        question = f"{question}\n\n--- file: {args.file.name} ---\n{content}"

    try:
        with console.status("[bold green]Thinking...[/bold green]"):
            answer, metadata = claude_client.ask(args.mode, question)
    except Exception as exc:
        console.print(f"[bold red]Error:[/bold red] {exc}")
        sys.exit(1)

    _print_answer(answer, metadata)

    logger.log_query({
        "mode": args.mode,
        "model": metadata["model"],
        "input_tokens": metadata["input_tokens"],
        "output_tokens": metadata["output_tokens"],
        "latency_ms": metadata["latency_ms"],
        "question": question[:200],
    })


if __name__ == "__main__":
    main()
