import pytest

from Interaction.http_payload import (
    json_safe,
    optional_integer,
    optional_task_steps,
    reject_unknown_fields,
    required_string,
)


def test_payload_parser_accepts_only_explicit_bounded_values() -> None:
    assert required_string({"name": "ALL-is-One"}, "name") == "ALL-is-One"
    assert optional_integer({}, "limit", default=10) == 10
    assert optional_task_steps({"steps": [" Első ", "Második"]}) == ("Első", "Második")
    assert json_safe({"items": ({"id": "one"},)}) == {"items": [{"id": "one"}]}


def test_payload_parser_rejects_ambiguous_or_unknown_values() -> None:
    with pytest.raises(ValueError, match="name is required"):
        required_string({}, "name")
    with pytest.raises(ValueError, match="must be an integer"):
        optional_integer({"limit": True}, "limit", default=10)
    with pytest.raises(ValueError, match="Unsupported action-review fields: hidden"):
        reject_unknown_fields({"hidden": True}, {"action"}, context="action-review")
