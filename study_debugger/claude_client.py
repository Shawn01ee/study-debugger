"""Anthropic API client wrapper.

TODO (implement with Claude Code):
- Load ANTHROPIC_API_KEY and STUDY_DEBUGGER_MODEL from .env (python-dotenv).
- Create an anthropic.Anthropic() client.
- ask(mode, question) ->
    build (system, user) via prompts.build_prompt
    call client.messages.create(...)
    parse the JSON text into schemas.StudyAnswer (pydantic validation)
    return (StudyAnswer, metadata) where metadata has model, input/output
    tokens, and latency_ms.

Do NOT hardcode the API key. Do NOT regex-parse — parse JSON and validate with
pydantic so bad responses fail loudly.
"""

from __future__ import annotations


def ask(mode: str, question: str):  # noqa: ANN201  (Claude Code fills the return type)
    raise NotImplementedError("Implement with Claude Code — see CLAUDE.md")
