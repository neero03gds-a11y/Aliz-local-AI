"""Explicit portable checkpoints, without disk access or canonical authority.

The caller supplies the trusted digest separately when restoring. A checksum in
an untrusted envelope alone is not authentication. Storage ports implement their
own encryption, authorization, and durable atomic writes.
"""
from __future__ import annotations

from dataclasses import fields, is_dataclass
from datetime import datetime
from enum import Enum
from hashlib import sha256
import hmac
import json
from typing import Mapping, Protocol


class StoragePort(Protocol):
    def save(self, key: str, state: Mapping[str, object]) -> None: ...
    def load(self, key: str) -> Mapping[str, object]: ...


def encode(value):
    if isinstance(value, Enum):
        return {"$enum": type(value).__name__, "value": value.value}
    if isinstance(value, datetime):
        return {"$datetime": value.isoformat()}
    if is_dataclass(value):
        return {"$type": type(value).__name__, "fields": {f.name: encode(getattr(value, f.name)) for f in fields(value) if f.init}}
    if isinstance(value, tuple):
        return {"$tuple": [encode(v) for v in value]}
    if isinstance(value, list):
        return [encode(v) for v in value]
    if isinstance(value, dict):
        if any(not isinstance(k, str) or k.startswith('$') for k in value):
            raise ValueError("Checkpoint maps require ordinary string keys.")
        return {k: encode(v) for k, v in value.items()}
    if value is None or type(value) in (str, int, bool, float):
        return value
    raise ValueError("Unsupported checkpoint value.")


def decode(value, types: Mapping[str, type]):
    if isinstance(value, list):
        return [decode(v, types) for v in value]
    if not isinstance(value, dict):
        if value is None or type(value) in (str, int, bool, float):
            return value
        raise ValueError("Invalid checkpoint primitive.")
    if "$tuple" in value:
        if set(value) != {"$tuple"} or not isinstance(value['$tuple'], list):
            raise ValueError("Invalid tuple encoding.")
        return tuple(decode(v, types) for v in value['$tuple'])
    if "$datetime" in value:
        if set(value) != {"$datetime"}:
            raise ValueError("Invalid timestamp encoding.")
        result = datetime.fromisoformat(value['$datetime'])
        if result.tzinfo is None:
            raise ValueError("Timezone required.")
        return result
    if "$enum" in value:
        cls = types.get(value['$enum'])
        if set(value) != {'$enum', 'value'} or cls is None or not issubclass(cls, Enum):
            raise ValueError("Unknown enum encoding.")
        return cls(value['value'])
    if "$type" in value:
        cls = types.get(value['$type'])
        if set(value) != {'$type', 'fields'} or cls is None or not is_dataclass(cls) or not isinstance(value['fields'], dict):
            raise ValueError("Unknown record encoding.")
        expected = {f.name for f in fields(cls) if f.init}
        if set(value['fields']) != expected:
            raise ValueError("Checkpoint record fields differ from the schema.")
        return cls(**{k: decode(v, types) for k, v in value['fields'].items()})
    if any(k.startswith('$') for k in value):
        raise ValueError("Unknown checkpoint tag.")
    return {k: decode(v, types) for k, v in value.items()}


def envelope(domain: str, scope, payload: dict) -> dict:
    body = {'schema_version': 1, 'domain': domain, 'scope': encode(scope), 'payload': encode(payload)}
    checksum = sha256(json.dumps(body, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()).hexdigest()
    return {**body, 'sha256': checksum}


def unpack(state: Mapping[str, object], domain: str, scope, expected_checksum: str, types: Mapping[str, type]) -> dict:
    if not isinstance(state, Mapping) or set(state) != {'schema_version', 'domain', 'scope', 'payload', 'sha256'}:
        raise ValueError("Invalid checkpoint envelope.")
    body = {k: state[k] for k in ('schema_version', 'domain', 'scope', 'payload')}
    digest = sha256(json.dumps(body, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()).hexdigest()
    if not isinstance(expected_checksum, str) or not isinstance(state['sha256'], str) or not hmac.compare_digest(digest, expected_checksum) or not hmac.compare_digest(digest, state['sha256']):
        raise ValueError("Checkpoint digest mismatch.")
    if type(state['schema_version']) is not int or state['schema_version'] != 1 or state['domain'] != domain or decode(state['scope'], types) != scope:
        raise ValueError("Checkpoint schema, domain or scope mismatch.")
    payload = decode(state['payload'], types)
    if not isinstance(payload, dict):
        raise ValueError("Checkpoint payload must be a map.")
    return payload


def assert_acyclic(edges: Mapping[str, tuple[str, ...]]) -> None:
    pending, complete = set(), set()

    def visit(node):
        if node in pending:
            raise ValueError('Cyclic checkpoint dependencies.')
        if node in complete:
            return
        pending.add(node)
        for target in edges.get(node, ()):
            if target in edges:
                visit(target)
        pending.remove(node)
        complete.add(node)

    for node in edges:
        visit(node)
