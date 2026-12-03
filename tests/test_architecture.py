"""Architecture contract: the code must match docs/architecture.md (runs in CI)."""
import ast
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
ROWS = re.findall(r"^\| ([^|]+) \| (app/[^|]+\.py) \| ([^|]+) \|$", (ROOT / "docs/architecture.md").read_text(), re.M)


def app_imports(path):
    tree = ast.parse((ROOT / path).read_text())
    mods = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.ImportFrom) and n.module and n.module.startswith("app"):
            mods.add(n.module)
        if isinstance(n, ast.Import):
            mods |= {a.name for a in n.names if a.name.startswith("app")}
    return mods


def test_every_container_has_its_module():
    assert len(ROWS) == 3
    for _, module, _ in ROWS:
        assert (ROOT / module).exists(), module


def test_every_module_is_in_the_diagram():
    mapped = {m for _, m, _ in ROWS}
    actual = {str(p.relative_to(ROOT)) for p in (ROOT / "app").glob("*.py") if p.name != "__init__.py"}
    assert actual == mapped, f"undocumented modules: {actual - mapped}"


def test_dependencies_follow_the_diagram():
    for container, module, allowed in ROWS:
        allowed_set = set() if "none" in allowed else {a.strip() for a in allowed.split(",")}
        extra = app_imports(module) - allowed_set
        assert not extra, f"{container} ({module}) imports {extra}, diagram allows {allowed_set or 'nothing'}"
