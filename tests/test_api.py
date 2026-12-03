from fastapi.testclient import TestClient

from app.api import app

c = TestClient(app)


def test_ask_routes_through_orchestrator_and_provider():
    r = c.post("/ask", json={"question": "What is a C4 diagram?"})
    assert r.status_code == 200 and r.json()["provider"] == "fake" and "C4" in r.json()["answer"]


def test_validation():
    assert c.post("/ask", json={"question": "x"}).status_code == 422


def test_ask_your_architecture_is_grounded():
    r = c.post("/ask-architecture", json={"question": "Which file implements the orchestrator?"}).json()
    assert "app/orchestrator.py" in r["answer"] and any("orchestrator" in g.lower() for g in r["grounding"])
