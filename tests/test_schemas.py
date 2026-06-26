import pytest
from pydantic import ValidationError

from study_debugger.schemas import StudyAnswer


def _valid_payload() -> dict:
    return {
        "stuck_point": "Confuses a pointer with the value it points to.",
        "prerequisites": ["variables", "memory addresses"],
        "intuition": "A pointer is a label that says 'the thing lives over there'.",
        "formal_explanation": "A pointer stores the memory address of a value.",
        "tiny_example": "int x = 10; int *p = &x;",
        "common_mistakes": ["dereferencing an uninitialized pointer"],
        "check_question": "What does *p give you after int *p = &x;?",
        "next_step": "Study the relationship between arrays and pointers.",
    }


def test_valid_answer_parses():
    ans = StudyAnswer(**_valid_payload())
    assert ans.stuck_point
    assert ans.prerequisites == ["variables", "memory addresses"]


def test_empty_lists_are_allowed():
    payload = _valid_payload()
    payload["prerequisites"] = []
    payload["common_mistakes"] = []
    ans = StudyAnswer(**payload)
    assert ans.prerequisites == []


def test_missing_required_field_fails():
    payload = _valid_payload()
    del payload["intuition"]
    with pytest.raises(ValidationError):
        StudyAnswer(**payload)


def test_schema_hint_lists_all_fields():
    hint = StudyAnswer.model_json_schema_hint()
    for key in _valid_payload():
        assert key in hint
