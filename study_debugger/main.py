"""Study Debugger CLI entry point.

Usage (target):
    python -m study_debugger.main ask "I don't understand pointers in C" --mode debug

TODO (implement with Claude Code):
- argparse with an `ask` subcommand: positional `question`, optional
  `--mode` (default "general"), optional `--file` to read a note/code file.
- Call claude_client.ask(mode, question).
- Pretty-print the StudyAnswer with `rich`.
- Call logger.log_query(...) with the metadata.

Keep it simple and beginner-readable.
"""

from __future__ import annotations


def main() -> None:
    raise NotImplementedError("Implement with Claude Code — see CLAUDE.md")


if __name__ == "__main__":
    main()
