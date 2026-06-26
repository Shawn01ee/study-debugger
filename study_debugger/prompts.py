"""Prompt construction for Study Debugger.

`build_prompt(mode, question)` returns a (system, user) tuple. The system
message defines the teaching persona and the required JSON shape; the user
message carries the learner's question plus a mode-specific instruction.
"""

from __future__ import annotations

from study_debugger.schemas import StudyAnswer

VALID_MODES = ("beginner", "debug", "exam", "code", "general")

_MODE_INSTRUCTIONS = {
    "beginner": "Assume no background. Favor intuition and a very small example. "
    "Keep prerequisites short and concrete.",
    "debug": "The learner is stuck. Focus the 'stuck_point' on the most likely "
    "single misunderstanding, then build up from there.",
    "exam": "Frame the answer for exam recall. Emphasize common_mistakes and make "
    "check_question exam-style.",
    "code": "The input may be source code. Explain behavior, flag bugs and "
    "complexity in common_mistakes, and make tiny_example runnable.",
    "general": "Give a balanced explanation across all sections.",
}

_SYSTEM = (
    "You are Study Debugger, a learning coach. You diagnose *where* a learner is "
    "stuck and explain step by step. Do not pad simple questions: leave "
    "prerequisites or common_mistakes empty when they don't apply.\n\n"
    "Respond with ONLY a JSON object (no markdown, no prose) with these keys: "
    f"{StudyAnswer.model_json_schema_hint()}. "
    "prerequisites and common_mistakes are arrays of strings; the rest are strings."
)


def build_prompt(mode: str, question: str) -> tuple[str, str]:
    """Return (system_prompt, user_prompt) for the given mode and question."""
    if mode not in VALID_MODES:
        raise ValueError(f"Unknown mode {mode!r}. Valid modes: {VALID_MODES}")
    if not question or not question.strip():
        raise ValueError("question must not be empty")

    user = f"[mode: {mode}] {_MODE_INSTRUCTIONS[mode]}\n\nLearner input:\n{question}"
    return _SYSTEM, user
