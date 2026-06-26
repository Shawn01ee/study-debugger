import pytest

from study_debugger.prompts import VALID_MODES, build_prompt


@pytest.mark.parametrize("mode", VALID_MODES)
def test_each_mode_builds(mode):
    system, user = build_prompt(mode, "What is a hash table?")
    assert "Study Debugger" in system
    assert f"[mode: {mode}]" in user
    assert "hash table" in user


def test_unknown_mode_raises():
    with pytest.raises(ValueError):
        build_prompt("wizard", "anything")


def test_empty_question_raises():
    with pytest.raises(ValueError):
        build_prompt("general", "   ")


def test_system_prompt_lists_json_keys():
    system, _ = build_prompt("general", "q")
    for key in ("stuck_point", "check_question", "next_step"):
        assert key in system
