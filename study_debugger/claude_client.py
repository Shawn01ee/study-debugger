from __future__ import annotations

import json
import time

import anthropic
from dotenv import load_dotenv
import os

from study_debugger.prompts import build_prompt
from study_debugger.schemas import StudyAnswer

load_dotenv()


def ask(mode: str, question: str) -> tuple[StudyAnswer, dict]:
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key or api_key == "your_api_key_here":
        raise ValueError(".env 파일에 ANTHROPIC_API_KEY를 설정해주세요.")

    model = os.getenv("STUDY_DEBUGGER_MODEL", "claude-haiku-4-5-20251001")

    client = anthropic.Anthropic(api_key=api_key)
    system_prompt, user_prompt = build_prompt(mode, question)

    start = time.monotonic()
    response = client.messages.create(
        model=model,
        max_tokens=2048,
        system=system_prompt,
        messages=[{"role": "user", "content": user_prompt}],
    )
    latency_ms = (time.monotonic() - start) * 1000

    raw = response.content[0].text
    data = json.loads(raw)
    answer = StudyAnswer.model_validate(data)

    metadata = {
        "model": response.model,
        "input_tokens": response.usage.input_tokens,
        "output_tokens": response.usage.output_tokens,
        "latency_ms": round(latency_ms, 1),
    }
    return answer, metadata
