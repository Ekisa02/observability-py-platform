"""Minimal service boundary for observability-py-platform."""


def health_check() -> dict[str, str]:
    return {"service": "observability-py-platform", "status": "ok"}
