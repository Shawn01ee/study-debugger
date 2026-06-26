# Study Debugger

Study Debugger is an AI-powered learning coach that helps students understand
difficult concepts step by step.

Instead of just giving an answer, it diagnoses *where* the learner is stuck and
breaks the concept down into prerequisites, intuition, formal explanation,
examples, common mistakes, an active-recall question, and a next step.

## Phase 1 (current)

A Python CLI app.

```bash
python -m study_debugger.main ask "I don't understand pointers in C" --mode debug
```

Modes: `beginner`, `debug`, `exam`, `code`, `general`.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # then put your real ANTHROPIC_API_KEY in .env
```

## Roadmap

See [PROJECT_ROADMAP.md](PROJECT_ROADMAP.md).

## Tech Stack

Python · Anthropic Claude API · Pydantic · Rich · Pytest · Ruff

## Skills Practiced

Python CLI development · API authentication · LLM prompt engineering ·
structured output design · Git/GitHub workflow · testing and logging

## Safety Note

Only upload or input materials you own, created yourself, or have permission to
use. Do not upload copyrighted lecture slides, textbook PDFs, LMS materials, or
third-party notes without permission.
