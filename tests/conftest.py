import pytest
import json
from agent.agent import CustomerSupportAgent
from judge.judge import ResponseJudge

@pytest.fixture
def agent():
    return CustomerSupportAgent()

@pytest.fixture
def judge():
    return ResponseJudge()

def load_test_cases():
    with open("data/test_cases.json") as f:
        return json.load(f)