"""Foundation health records.

T01 has no feature behavior, so the only observable domain state is whether each
infrastructure boundary can be reached. ``DC-OPS-001`` asks for lifecycle states to be
domain-visible rather than ad hoc, which is why this lives in ``domain`` rather than in
the adapter or API layer.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class HealthState(StrEnum):
    READY = "ready"
    NOT_CONFIGURED = "not_configured"
    UNAVAILABLE = "unavailable"


@dataclass(frozen=True, slots=True)
class ComponentHealth:
    name: str
    state: HealthState
    detail: str | None = None


@dataclass(frozen=True, slots=True)
class FoundationHealth:
    application: str
    version: str
    components: tuple[ComponentHealth, ...]

    @property
    def ready(self) -> bool:
        return all(component.state is not HealthState.UNAVAILABLE for component in self.components)
