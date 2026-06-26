"""JSONL query logger.

TODO (implement with Claude Code):
- log_query(record: dict) appends one JSON line to logs/queries.jsonl.
- Create the logs/ directory if missing.
- Suggested fields: timestamp, mode, model, input_tokens, output_tokens,
  latency_ms, question (truncated). Logging tokens + latency now makes Phase 4
  monitoring almost free.
"""

from __future__ import annotations


def log_query(record: dict) -> None:
    raise NotImplementedError("Implement with Claude Code — see CLAUDE.md")
