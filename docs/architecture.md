# Architecture (C4)

Drawn **before** writing code. Every container maps to exactly one Python module; `tests/test_architecture.py` enforces it.

## Level 1: System context
```mermaid
C4Context
  title Ask AI service: system context
  Person(user, "User", "Asks questions over HTTP")
  System(ask, "Ask AI service", "Answers questions using an LLM")
  System_Ext(llm, "Model provider", "Gemini in the guide; Ollama locally")
  Rel(user, ask, "POST /ask", "JSON/HTTPS")
  Rel(ask, llm, "generate()", "HTTPS")
```

## Level 2: Containers
```mermaid
C4Container
  title Ask AI service: containers
  Person(user, "User")
  Container_Boundary(svc, "Ask AI service") {
    Container(api, "API", "FastAPI", "HTTP endpoints and validation")
    Container(orch, "Orchestrator", "Python", "Builds prompts, calls the provider, shapes answers")
    Container(prov, "Model provider adapter", "Python", "One interface; Gemini / Ollama / Fake implementations")
  }
  System_Ext(llm, "Model provider")
  Rel(user, api, "POST /ask")
  Rel(api, orch, "answer()")
  Rel(orch, prov, "generate()")
  Rel(prov, llm, "HTTPS")
```

<!-- containers: machine-readable mapping used by the architecture contract -->
| Container | Module | May depend on |
|---|---|---|
| API | app/api.py | app.orchestrator |
| Orchestrator | app/orchestrator.py | app.providers |
| Model provider adapter | app/providers.py | (none) |
