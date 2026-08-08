"""Bounded JSON payload parsing shared by loopback Interaction adapters."""

from __future__ import annotations

from typing import Any, Mapping


def required_string(payload: Mapping[str, Any], field: str) -> str:
    value = optional_string(payload, field)
    if value is None:
        raise ValueError(f"{field} is required.")
    return value


def optional_string(payload: Mapping[str, Any], field: str) -> str | None:
    value = payload.get(field)
    if value is None:
        return None
    if not isinstance(value, str):
        raise ValueError(f"{field} must be a string.")
    return value


def optional_integer(payload: Mapping[str, Any], field: str, *, default: int) -> int:
    value = payload.get(field, default)
    if not isinstance(value, int) or isinstance(value, bool):
        raise ValueError(f"{field} must be an integer.")
    return value


def reject_unknown_fields(
    payload: Mapping[str, Any],
    allowed: set[str],
    *,
    context: str,
) -> None:
    unknown = set(payload) - allowed
    if unknown:
        raise ValueError(f"Unsupported {context} fields: {', '.join(sorted(unknown))}.")


def optional_task_steps(payload: Mapping[str, Any]) -> tuple[str, ...]:
    value = payload.get("steps", ())
    if not isinstance(value, list) or any(not isinstance(item, str) for item in value):
        raise ValueError("steps must be a list of strings.")
    return tuple(item.strip() for item in value)


def json_safe(value: object) -> object:
    if isinstance(value, Mapping):
        return {str(key): json_safe(item) for key, item in value.items()}
    if isinstance(value, tuple):
        return [json_safe(item) for item in value]
    return value
