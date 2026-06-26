from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

_LOG_PATH = Path("logs/queries.jsonl")


def log_query(record: dict) -> None:
    _LOG_PATH.parent.mkdir(exist_ok=True)
    entry = {"timestamp": datetime.now(timezone.utc).isoformat(), **record}
    with _LOG_PATH.open("a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")
