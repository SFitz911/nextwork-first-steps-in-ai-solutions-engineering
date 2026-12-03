"""API container: HTTP only. Depends on the orchestrator, never on providers directly."""
from fastapi import FastAPI
from pydantic import BaseModel, Field

from app.orchestrator import answer, answer_about_architecture

app = FastAPI(title="Ask AI service")


class Ask(BaseModel):
    question: str = Field(min_length=3, max_length=2000)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ask")
def ask(body: Ask):
    return answer(body.question)


@app.post("/ask-architecture")
def ask_architecture(body: Ask):
    """Secret mission: answer questions about this service's own architecture, grounded in docs/architecture.md."""
    return answer_about_architecture(body.question)
