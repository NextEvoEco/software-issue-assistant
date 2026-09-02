from __future__ import annotations

import os
from pathlib import Path

from llm.models import SECRET_ENV_NAMES


class EnvSecretReader:
    def __init__(self, env_path: str | Path = ".env") -> None:
        self.env_path = Path(env_path)

    def get(self, env_name: str) -> str | None:
        value = os.environ.get(env_name)
        if value:
            return value
        return self._read_dotenv().get(env_name)

    def provider_secret_states(self):
        states = []
        for provider, env_name in SECRET_ENV_NAMES.items():
            value = self.get(env_name)
            states.append(
                {
                    "provider": provider,
                    "env_name": env_name,
                    "configured": bool(value),
                    "mask": mask_secret(value),
                }
            )
        return states

    def _read_dotenv(self) -> dict[str, str]:
        if not self.env_path.exists():
            return {}
        values: dict[str, str] = {}
        for raw_line in self.env_path.read_text(encoding="utf-8").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            values[key.strip()] = value.strip().strip("\"'")
        return values


def mask_secret(value: str | None) -> str | None:
    if not value:
        return None
    if len(value) <= 8:
        return "********"
    return f"{value[:2]}****{value[-2:]}"
