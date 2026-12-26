import pytest
from fastapi import HTTPException

from services.practice import practice_quiz


def test_practice_uses_source_and_excludes_previous_questions():
    text = "Plants turn sunlight into chemical energy. Green leaves contain chlorophyll."
    first = practice_quiz(text)
    assert len(first) == 5
    previous = {q["question"] for q in first}
    for q in first + practice_quiz(text, previous):
        assert q["answer"] in q["options"]
        assert len(set(q["options"])) == 4
        assert q["answer"] in q["explanation"].lower()
    assert not previous.intersection(q["question"] for q in practice_quiz(text, previous))


def test_short_document_is_rejected():
    with pytest.raises(HTTPException) as error:
        practice_quiz("one word")
    assert error.value.status_code == 422
