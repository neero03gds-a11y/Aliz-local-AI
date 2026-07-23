"""Local terminal reference adapter for the User Interaction Contract."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
import json
from typing import Mapping, Protocol, Sequence

from Core.ai_interaction import InteractionPurpose
from Core.user_interaction import (
    UserInteractionRequest,
    UserInteractionResponse,
    UserInteractionStatus,
    UserInteractionKind,
    UserInteractionView,
)


class InteractionGateway(Protocol):
    def handle_user_interaction(self, request: UserInteractionRequest) -> UserInteractionResponse: ...


@dataclass(frozen=True, slots=True)
class CLIResult:
    exit_code: int
    output: str


class LocalCLIAdapter:
    """Parse explicit local commands and render neutral Core responses."""

    def execute(self, gateway: InteractionGateway, argv: Sequence[str]) -> CLIResult:
        try:
            request = self.parse(argv)
        except ValueError as error:
            return CLIResult(2, f"Command error: {error}")
        response = gateway.handle_user_interaction(request)
        return CLIResult(
            0 if response.status is UserInteractionStatus.SUCCESS else 1,
            self.render(response, request.view),
        )

    def parse(self, argv: Sequence[str]) -> UserInteractionRequest:
        parser = argparse.ArgumentParser(prog="all-is-one", add_help=False, exit_on_error=False)
        subparsers = parser.add_subparsers(dest="command", required=True)
        status = subparsers.add_parser("status", add_help=False, exit_on_error=False)
        status.add_argument("--diagnostic", action="store_true")
        skill = subparsers.add_parser("skill", add_help=False, exit_on_error=False)
        skill.add_argument("skill_id")
        skill.add_argument("--diagnostic", action="store_true")
        ai = subparsers.add_parser("ai", add_help=False, exit_on_error=False)
        ai.add_argument("provider_id")
        ai.add_argument("model")
        ai.add_argument("text")
        ai.add_argument("--purpose", choices=tuple(purpose.value for purpose in InteractionPurpose), default="chat")
        ai.add_argument("--diagnostic", action="store_true")
        try:
            arguments = parser.parse_args(tuple(argv))
        except (argparse.ArgumentError, SystemExit) as error:
            raise ValueError("Use: status | skill <skill-id> | ai <provider-id> <model> <text>.") from error
        view = UserInteractionView.DIAGNOSTIC if arguments.diagnostic else UserInteractionView.HUMAN
        if arguments.command == "status":
            return UserInteractionRequest(UserInteractionKind.STATUS, view)
        if arguments.command == "skill":
            return UserInteractionRequest(UserInteractionKind.SKILL, view, skill_id=arguments.skill_id)
        return UserInteractionRequest(
            UserInteractionKind.AI,
            view,
            provider_id=arguments.provider_id,
            model=arguments.model,
            user_text=arguments.text,
            purpose=InteractionPurpose(arguments.purpose),
        )

    @staticmethod
    def render(response: UserInteractionResponse, view: UserInteractionView) -> str:
        if view is UserInteractionView.HUMAN:
            return response.human_message
        return json.dumps(
            {
                "request_id": response.request_id,
                "kind": response.kind.value,
                "status": response.status.value,
                "reason": response.reason,
                "human_message": response.human_message,
                "diagnostic": _json_safe(response.diagnostic),
            },
            ensure_ascii=False,
            indent=2,
            sort_keys=True,
        )


def _json_safe(value: object) -> object:
    if isinstance(value, Mapping):
        return {str(key): _json_safe(item) for key, item in value.items()}
    if isinstance(value, tuple):
        return [_json_safe(item) for item in value]
    return value
