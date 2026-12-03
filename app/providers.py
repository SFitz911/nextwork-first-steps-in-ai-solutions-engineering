"""Model provider adapter container: one interface, several implementations. Imports nothing from app.*"""
import os


class FakeProvider:
    """Deterministic provider for tests and CI (no network, no key)."""
    name = "fake"

    def generate(self, prompt: str) -> str:
        last = prompt.strip().splitlines()[-1]
        facts = [l for l in prompt.splitlines() if l.startswith("- ")]
        return (facts[0][2:] + ".") if facts else f"(fake answer) {last}"


class OllamaProvider:
    name = "ollama"

    def __init__(self, model=None):
        self.model = model or os.environ.get("OLLAMA_MODEL", "qwen2.5:1.5b")

    def generate(self, prompt: str) -> str:
        import ollama
        return ollama.generate(model=self.model, prompt=prompt, options={"temperature": 0.2})["response"]


class GeminiProvider:
    """What the guide uses. Needs GEMINI_API_KEY (not used in this repo's runs)."""
    name = "gemini"

    def generate(self, prompt: str) -> str:
        from google import genai
        client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
        return client.models.generate_content(model="gemini-2.0-flash", contents=prompt).text


def get_provider():
    return {"fake": FakeProvider, "ollama": OllamaProvider, "gemini": GeminiProvider}[os.environ.get("PROVIDER", "fake")]()
