import pytest
from src.outline.guard import run_outline_agent_with_guard

class FakeAgent:
    def __init__(self, responses):
        self.responses = responses
        self.calls = 0

    def run(self, _):
        response = self.responses[self.calls]
        self.calls += 1
        return response


def test_guard_recovers_after_failure():
    invalid = {"bad": "data"}
    valid = {
        "title": "Recovered",
        "sections": [
            {"id": "a", "heading": "A", "goal": "A", "target_words": 100},
            {"id": "b", "heading": "B", "goal": "B", "target_words": 100},
            {"id": "c", "heading": "C", "goal": "C", "target_words": 100}
        ],
        "estimated_total_words": 300
    }

    agent = FakeAgent([invalid, valid])
    outline = run_outline_agent_with_guard(agent, topic="test", max_retries=1)

    assert outline.title == "Recovered"


def test_guard_fails_after_retries():
    agent = FakeAgent([{"x": 1}, {"y": 2}])

    with pytest.raises(RuntimeError):
        run_outline_agent_with_guard(agent, topic="test", max_retries=1)
