"""Pydantic schema for a structured study answer.

The Claude API is asked to return JSON matching this shape, which we then
validate. Validating with pydantic (instead of regex-parsing free text) means a
malformed response fails loudly instead of silently producing garbage.
"""

from __future__ import annotations

from pydantic import BaseModel, Field


class StudyAnswer(BaseModel):
    """One structured, step-by-step learning answer."""

    stuck_point: str = Field(
        ..., description="What the learner most likely misunderstands."
    )
    prerequisites: list[str] = Field(
        default_factory=list,
        description="Concepts you need first. May be empty for simple questions.",
    )
    intuition: str = Field(..., description="Plain-language / analogy explanation.")
    formal_explanation: str = Field(..., description="The precise explanation.")
    tiny_example: str = Field(..., description="A minimal worked example.")
    common_mistakes: list[str] = Field(
        default_factory=list, description="Frequent errors learners make."
    )
    check_question: str = Field(
        ..., description="One active-recall question to test understanding."
    )
    next_step: str = Field(..., description="What to study next.")

    @classmethod
    def model_json_schema_hint(cls) -> str:
        """A compact field list to embed in the prompt so the model knows the keys."""
        return ", ".join(cls.model_fields.keys())
