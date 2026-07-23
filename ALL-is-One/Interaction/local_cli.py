"""Local terminal reference adapter for the User Interaction Contract."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
import json
from typing import Callable, Mapping, Protocol, Sequence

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


class InteractionSessionGateway(Protocol):
    def open_interaction_session(self, *, provider_id: str, model: str, source: str): ...

    def continue_interaction_session(self, session_id: str, user_message: str): ...

    def close_interaction_session(self, session_id: str): ...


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
        skill.add_argument("--workspace")
        skill.add_argument("--diagnostic", action="store_true")
        ai = subparsers.add_parser("ai", add_help=False, exit_on_error=False)
        ai.add_argument("provider_id")
        ai.add_argument("model")
        ai.add_argument("text")
        ai.add_argument("--purpose", choices=tuple(purpose.value for purpose in InteractionPurpose), default="chat")
        ai.add_argument("--approve-remote", action="store_true")
        ai.add_argument("--diagnostic", action="store_true")
        try:
            arguments = parser.parse_args(tuple(argv))
        except (argparse.ArgumentError, SystemExit) as error:
            raise ValueError("Use: status | skill <skill-id> | ai <provider-id> <model> <text>.") from error
        view = UserInteractionView.DIAGNOSTIC if arguments.diagnostic else UserInteractionView.HUMAN
        if arguments.command == "status":
            return UserInteractionRequest(UserInteractionKind.STATUS, view)
        if arguments.command == "skill":
            parameters = {"workspace": arguments.workspace} if arguments.workspace else {}
            return UserInteractionRequest(
                UserInteractionKind.SKILL,
                view,
                skill_id=arguments.skill_id,
                skill_parameters=parameters,
            )
        return UserInteractionRequest(
            UserInteractionKind.AI,
            view,
            provider_id=arguments.provider_id,
            model=arguments.model,
            user_text=arguments.text,
            purpose=InteractionPurpose(arguments.purpose),
            approve_remote_transmission=arguments.approve_remote,
        )

    def run_session(
        self,
        gateway: InteractionSessionGateway,
        argv: Sequence[str],
        *,
        read_input: Callable[[str], str] = input,
        write_output: Callable[[str], None] = print,
    ) -> CLIResult:
        """Run an ephemeral local REPL without giving the adapter provider authority."""
        try:
            arguments = self._parse_session(argv)
        except ValueError as error:
            return CLIResult(2, f"Command error: {error}")
        opening = gateway.open_interaction_session(
            provider_id=arguments.provider_id,
            model=arguments.model,
            source="local_cli_session",
        )
        write_output(opening.human_message)
        if arguments.diagnostic:
            write_output(json.dumps(_json_safe(opening.diagnostic), ensure_ascii=False, indent=2, sort_keys=True))
        try:
            while True:
                try:
                    user_message = read_input("You > ")
                except EOFError:
                    user_message = "/exit"
                if user_message.strip().lower() in {"/exit", "/quit", "exit", "quit"}:
                    break
                if not user_message.strip():
                    continue
                turn = gateway.continue_interaction_session(opening.session_id, user_message)
                write_output(turn.human_message)
                if arguments.diagnostic:
                    write_output(
                        json.dumps(
                            _json_safe(
                                {
                                    "session_id": turn.session_id,
                                    "message_count": turn.message_count,
                                    "provider_id": turn.response.provider_id,
                                    "model": turn.response.model,
                                    "status": turn.response.status.value,
                                    "content_origin": (
                                        turn.response.content_origin.value
                                        if turn.response.content_origin is not None
                                        else None
                                    ),
                                }
                            ),
                            ensure_ascii=False,
                            indent=2,
                            sort_keys=True,
                        )
                    )
        finally:
            summary = gateway.close_interaction_session(opening.session_id)
            write_output(f"ALL-is-One session closed. Temporary messages discarded: {summary.message_count}.")
        return CLIResult(0, "")

    @staticmethod
    def _parse_session(argv: Sequence[str]) -> argparse.Namespace:
        parser = argparse.ArgumentParser(prog="all-is-one session", add_help=False, exit_on_error=False)
        parser.add_argument("provider_id")
        parser.add_argument("model")
        parser.add_argument("--diagnostic", action="store_true")
        try:
            return parser.parse_args(tuple(argv))
        except (argparse.ArgumentError, SystemExit) as error:
            raise ValueError("Use: session <provider-id> <model> [--diagnostic].") from error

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
