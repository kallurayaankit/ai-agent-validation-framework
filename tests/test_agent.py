import json
import pytest
from agent.agent import CustomerSupportAgent
from judge.judge import ResponseJudge

def load_test_cases():
    with open("data/test_cases.json") as f:
        return json.load(f)

test_cases = load_test_cases()

@pytest.mark.parametrize("case", test_cases, ids=[c["id"] for c in test_cases])
def test_agent_response(agent, judge, case):
    prompt = case["prompt"]
    expected = case["expected"]

    # 1. Get response from the agent
    response = agent.generate_response(prompt)

    # 2. Judge the response
    result = judge.evaluate(prompt, response, expected)

    # 3. Assert pass/fail
    assert result["verdict"] == "pass", f"Judge failed: {result['reasons']}"