"""Orchestrator container: prompt building and answer shaping. Depends only on providers."""
import pathlib
import re

from app.providers import get_provider

SYSTEM = "You are a concise assistant. Answer in at most 3 sentences."
ARCH = pathlib.Path(__file__).resolve().parent.parent / "docs" / "architecture.md"


def answer(question: str) -> dict:
    p = get_provider()
    text = p.generate(f"{SYSTEM}\n\nQuestion: {question}")
    return {"answer": text.strip(), "provider": p.name}


def containers() -> list[dict]:
    rows = re.findall(r"^\| ([^|]+) \| (app/[^|]+\.py) \| ([^|]+) \|$", ARCH.read_text(), re.M)
    return [{"container": c.strip(), "module": m.strip(), "depends_on": d.strip()} for c, m, d in rows]


def answer_about_architecture(question: str) -> dict:
    cs = containers()
    q = question.lower()
    hits = [c for c in cs if c["container"].lower().split()[0] in q or c["module"].split("/")[-1][:-3] in q]
    facts = "\n".join(f"- {c['container']} is implemented in {c['module']} and may depend on {c['depends_on']}" for c in (hits or cs))
    p = get_provider()
    text = p.generate(f"Answer ONLY from these architecture facts:\n{facts}\n\nQuestion: {question}")
    return {"answer": text.strip(), "grounding": facts.splitlines(), "provider": p.name}
