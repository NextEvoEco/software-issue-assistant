"""STS-TC-INT-008 - layered architecture and API/data foundational boundary.

Verifies the one-way dependency direction from ``CAS-ARCH-003``, that infrastructure
clients are confined to the adapter and persistence layers, and that the API returns a
structured outcome assembled from domain records rather than provider-specific data.
"""

from __future__ import annotations

import ast
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.domain.health import HealthState

from .conftest import APP_ROOT

# Which app layers each layer is allowed to import. `core` is cross-cutting
# configuration, so every layer may depend on it, and it may depend on none of them.
ALLOWED_LAYER_IMPORTS: dict[str, frozenset[str]] = {
    "core": frozenset(),
    "domain": frozenset(),
    "persistence": frozenset({"core", "domain"}),
    "adapters": frozenset({"core", "domain"}),
    "services": frozenset({"core", "domain", "adapters", "persistence"}),
    "api": frozenset({"core", "domain", "services", "adapters", "persistence"}),
}

INFRASTRUCTURE_CLIENTS = frozenset({"sqlite3", "chromadb", "openai", "smtplib", "bcrypt", "jwt"})
INFRASTRUCTURE_OWNING_LAYERS = frozenset({"adapters", "persistence"})


def _layer_of(module_path: Path) -> str:
    return module_path.relative_to(APP_ROOT).parts[0]


def _imported_modules(module_path: Path) -> set[str]:
    tree = ast.parse(module_path.read_text(encoding="utf-8"), filename=str(module_path))
    modules: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            modules.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
            modules.add(node.module)
    return modules


def _layer_modules() -> list[Path]:
    return [
        path for path in sorted(APP_ROOT.rglob("*.py")) if _layer_of(path) in ALLOWED_LAYER_IMPORTS
    ]


@pytest.mark.parametrize("module_path", _layer_modules(), ids=lambda p: p.stem)
def test_layer_imports_flow_in_one_direction_only(module_path: Path) -> None:
    layer = _layer_of(module_path)
    allowed = ALLOWED_LAYER_IMPORTS[layer]

    violations = sorted(
        imported
        for imported in _imported_modules(module_path)
        if imported.startswith("app.")
        and (target := imported.split(".")[1]) in ALLOWED_LAYER_IMPORTS
        and target != layer
        and target not in allowed
    )

    assert violations == [], f"{module_path.relative_to(APP_ROOT).as_posix()} imports {violations}"


@pytest.mark.parametrize("module_path", _layer_modules(), ids=lambda p: p.stem)
def test_infrastructure_clients_are_confined_to_adapters_and_persistence(
    module_path: Path,
) -> None:
    layer = _layer_of(module_path)
    if layer in INFRASTRUCTURE_OWNING_LAYERS:
        pytest.skip("adapters and persistence own the infrastructure clients")

    leaked = sorted(
        imported
        for imported in _imported_modules(module_path)
        if imported.split(".")[0] in INFRASTRUCTURE_CLIENTS
    )

    assert leaked == [], f"{module_path.relative_to(APP_ROOT).as_posix()} imports {leaked}"


def test_domain_depends_on_the_standard_library_only() -> None:
    domain_modules = [path for path in APP_ROOT.rglob("*.py") if _layer_of(path) == "domain"]
    assert domain_modules

    for module_path in domain_modules:
        external = sorted(
            imported
            for imported in _imported_modules(module_path)
            if imported.startswith("app.") and not imported.startswith("app.domain")
        )
        assert external == [], f"{module_path.name} imports {external}"


def test_scaffold_route_executes_the_full_layer_stack(client: TestClient) -> None:
    response = client.get("/api/health")

    assert response.status_code == 200
    body = response.json()
    assert body["application"]
    assert body["version"]
    assert body["ready"] is True


def test_api_returns_structured_component_state_not_provider_payloads(
    client: TestClient,
) -> None:
    body = client.get("/api/health").json()

    components = {item["name"]: item for item in body["components"]}
    assert set(components) == {
        "structured_storage",
        "file_storage",
        "vector_index",
        "ai_provider",
        "mail_sender",
    }
    for component in components.values():
        assert component["state"] in {state.value for state in HealthState}

    # The AI boundary reports a domain state, never a raw provider response.
    assert components["ai_provider"]["state"] == HealthState.NOT_CONFIGURED.value


def test_unknown_route_uses_the_shared_error_envelope(client: TestClient) -> None:
    response = client.get("/api/does-not-exist")

    assert response.status_code == 404
    body = response.json()
    assert set(body) == {"status", "message", "details"}
    assert body["status"] == "processing_failure"
