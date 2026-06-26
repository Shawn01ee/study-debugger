# Claude Instructions for Study Debugger

## Project Identity

This project is **Study Debugger**. It is NOT a university-course-specific
chatbot — do not use specific university course codes as product categories.
It helps students understand difficult concepts step by step by diagnosing
where they are stuck.

## Core Learning Mechanism

Answers follow this learning structure (not every mode uses every section —
keep it adaptive, don't pad simple questions):

1. Stuck point diagnosis
2. Prerequisites
3. Intuition
4. Formal explanation
5. Tiny example
6. Common mistakes
7. Check-your-understanding question
8. Next step

## Phase 1 Goal

Build a Python CLI app. The user should be able to run:

```bash
python -m study_debugger.main ask "I don't understand pointers in C" --mode debug
```

The CLI should:
- Read the question (and optional file) from the terminal
- Build a structured prompt (see `prompts.py`)
- Call the Claude API (`claude_client.py`)
- Return a structured learning answer validated against `schemas.py`
- Log query metadata (mode, model, tokens, latency) to `logs/queries.jsonl`
- Never store API keys in source code

### Modes (MVP)
`beginner`, `debug`, `exam`, `code`, `general`

### Already implemented (do not rewrite unless asked)
- `study_debugger/schemas.py` — pydantic `StudyAnswer` model
- `study_debugger/prompts.py` — `build_prompt(mode, question)`
- `tests/test_schemas.py`, `tests/test_prompts.py`

### To implement
- `study_debugger/claude_client.py` — call the API, return a validated `StudyAnswer`
- `study_debugger/logger.py` — append a JSONL record per query
- `study_debugger/main.py` — argparse CLI wiring it all together

### Structured output
Prefer asking the model to return JSON that matches `StudyAnswer`, then parse
with pydantic. Do NOT regex-parse free-form text — it breaks too easily.

## Stack
Python, anthropic SDK, python-dotenv, pydantic, rich, pytest, ruff.

Read `ANTHROPIC_API_KEY` and `STUDY_DEBUGGER_MODEL` from `.env` via
python-dotenv.

## Safety / Copyright

Uploads may come later, but never encourage users to upload copyrighted lecture
slides, textbook PDFs, LMS materials, or third-party notes without permission.
Use general study domains: Programming, Algorithms, Databases, Math, Writing,
General Study.

## After implementing
Tell me exactly which files changed and which command to run next. Then run
`pytest` and `ruff check .`.
