import pytest

from Core.option_generation import CognitiveOption, OptionGenerationService, OptionKind


def option(identifier: str) -> CognitiveOption:
    return CognitiveOption(identifier, OptionKind.CANDIDATE, f"option.{identifier}", ("support",), (), True, True)


def test_option_generation_always_adds_no_action_last() -> None:
    result = OptionGenerationService().build((option("b"), option("a")))
    assert tuple(item.option_id for item in result) == ("a", "b", "core:no-action")
    assert result[-1].kind is OptionKind.NO_ACTION
    assert all(item.diagnostic()["execution_enabled"] is False for item in result)
    assert all(item.diagnostic()["contains_operation"] is False for item in result)


def test_callers_cannot_supply_or_replace_reserved_no_action() -> None:
    supplied = CognitiveOption("fake", OptionKind.NO_ACTION, "fake", (), (), True, False)
    with pytest.raises(ValueError, match="reserved"):
        OptionGenerationService().build((supplied,))


def test_option_generation_is_bounded_and_unique() -> None:
    repeated = option("same")
    with pytest.raises(ValueError, match="identifiers must be unique"):
        OptionGenerationService().build((repeated, repeated))
    with pytest.raises(ValueError, match="At most seven"):
        OptionGenerationService().build(tuple(option(str(value)) for value in range(8)))
