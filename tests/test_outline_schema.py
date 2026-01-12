import pytest
from src.outline.schema import OutlineSchema

def test_outline_schema_valid():
    data = {
        "title": "Valid Outline",
        "sections": [
            {"id": "a", "heading": "A", "goal": "A", "target_words": 100},
            {"id": "b", "heading": "B", "goal": "B", "target_words": 100},
            {"id": "c", "heading": "C", "goal": "C", "target_words": 100}
        ],
        "estimated_total_words": 300
    }

    outline = OutlineSchema.model_validate(data)
    assert outline.estimated_total_words == 300


def test_duplicate_ids_fail():
    data = {
        "title": "Duplicate IDs",
        "sections": [
            {"id": "a", "heading": "A", "goal": "A", "target_words": 100},
            {"id": "a", "heading": "B", "goal": "B", "target_words": 100},
            {"id": "c", "heading": "C", "goal": "C", "target_words": 100}
        ],
        "estimated_total_words": 300
    }

    with pytest.raises(ValueError):
        OutlineSchema.model_validate(data)
