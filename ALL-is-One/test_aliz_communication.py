"""Deferred local communication checks; no provider or audio device is used."""
from datetime import datetime, timezone

import pytest

from Core.core import Core
from Core.Identity.identity import AuthenticationContext, AssuranceLevel, IdentityRegistry
from Core.Identity.security import SecurityFoundation
from Core.user_interaction import UserInteractionResponse, UserInteractionStatus
from Interaction.aliz_communication import AlizCommunicationGateway
from Interaction.voice_capture import VoiceTranscriptSegment
from Language.Input.Speech import SpeechState
from test_aliz_domain_scaffold import constitution, runtime
from test_aliz_interpretation_bridge import deny_network  # shared autouse socket blocker


@pytest.fixture
def environment(tmp_path, monkeypatch):
    identities = IdentityRegistry.initialize_owner('Fixture owner')
    security = SecurityFoundation.initialize(identities.owner.id)
    security.register_device('macos:fixture')
    core = Core(constitution(tmp_path), identity_registry=identities, security_foundation=security)
    def forbidden(*args, **kwargs):
        raise AssertionError('No AI provider may run in communication checks.')
    monkeypatch.setattr(core._ai_interactions, 'interact', forbidden)
    core.start(runtime())
    auth = AuthenticationContext(identities.owner.id, AssuranceLevel.HIGH, 'macos:fixture')
    try:
        yield core, auth, security
    finally:
        core.stop()


def test_text_and_final_native_transcript_share_conversation(environment):
    core, auth, _ = environment
    gateway = AlizCommunicationGateway.open(core, auth)
    written = gateway.text('Írott kérdés')
    gateway.speech_transition(SpeechState.ACTIVE)
    now = datetime.now(timezone.utc)
    assert gateway.native_segment(VoiceTranscriptSegment(1, 'Hang', now, False)) is None
    spoken = gateway.native_segment(VoiceTranscriptSegment(1, 'Hangos kérdés', now, True))
    assert written.source.conversation_id == spoken.source.conversation_id
    assert spoken.source.finality.value == 'final'
    assert len(spoken.local_pipeline.stages) == 6
    with pytest.raises(ValueError, match='finalized'):
        gateway.native_segment(VoiceTranscriptSegment(1, 'Ismétlés', now, True))


def test_existing_core_path_uses_same_input_without_provider(environment, monkeypatch):
    core, auth, _ = environment
    gateway = AlizCommunicationGateway.open(core, auth)
    turn = gateway.text('Helyi próba')
    request = gateway.prepare_message(turn.source.request_id)
    def local_reply(_core, req):
        return UserInteractionResponse(req.id, req.kind, UserInteractionStatus.SUCCESS,
            datetime.now(timezone.utc), 'Helyi válasz')
    monkeypatch.setattr(core._user_interactions, 'handle', local_reply)
    response = core.handle_user_interaction(request)
    assert response.diagnostic['aliz_language']['input']['input']['input_id'] == turn.source.input_id
    plan = gateway.complete_message(response)
    assert plan.text == 'Helyi válasz'


def test_memory_requires_explicit_remember_and_stays_project_scoped(environment):
    core, auth, _ = environment
    session = core.open_aliz_communication(auth, project_id='one')
    turn = session.submit_text('Személyes helyi szöveg')
    assert session.recall(query='') == ()
    entry = session.remember(turn.source.request_id, summary='Tulajdonos által megadott összegzés')
    other = core.open_aliz_communication(auth, project_id='two')
    assert other.recall(query='') == ()
    assert session.recall(query='összegzés')[0].entry_id == entry.entry_id
    assert not entry.canonical
    session.forget(entry.entry_id)
    assert session.recall(query='') == ()


def test_interruption_does_not_claim_complete_speech_delivery(environment):
    core, auth, _ = environment
    session = core.open_aliz_communication(auth)
    turn = session.submit_text('Kérdés')
    session.record_reply(turn.source.request_id, text='Válasz', origin='offline_fixture')
    session.speech_transition(SpeechState.ACTIVE)
    delivery = session.plan_speech_reply(turn.source.request_id)
    session.report_delivery(delivery.delivery_id, 2)
    session.speech_transition(SpeechState.PAUSED)
    with pytest.raises(ValueError):
        session.report_delivery(delivery.delivery_id, 6, finished=True)


def test_dialogue_repair_rejects_old_pending_response(environment):
    core, auth, _ = environment
    gateway = AlizCommunicationGateway.open(core, auth)
    turn = gateway.text('Pontosítandó kérdés')
    request = gateway.prepare_message(turn.source.request_id)
    state = gateway.conversation.dialogue()
    gateway.conversation.set_field(turn.source.request_id, name='topic', value='javított',
                                   expected_revision=state.revision)
    response = UserInteractionResponse(request.id, request.kind, UserInteractionStatus.SUCCESS,
        datetime.now(timezone.utc), 'Korábbi válasz')
    with pytest.raises(ValueError, match='Dialogue changed'):
        gateway.complete_message(response)


def test_closed_session_request_cannot_fall_back_to_legacy_chat(environment):
    core, auth, _ = environment
    gateway = AlizCommunicationGateway.open(core, auth)
    turn = gateway.text('Kérdés')
    request = gateway.prepare_message(turn.source.request_id)
    gateway.close()
    with pytest.raises(RuntimeError, match='no longer available'):
        core.handle_user_interaction(request)


def test_core_stop_erases_session_and_legacy_history(environment):
    core, auth, _ = environment
    session = core.open_aliz_communication(auth)
    session.submit_text('Kérdés')
    core._user_interactions._temporary_conversations[session.session_id] = [('user', 'fixture')]
    core.stop()
    assert session.session_id not in core._user_interactions._temporary_conversations
    core.start(runtime())
    with pytest.raises(RuntimeError, match='closed'):
        session.recall(query='')


def test_revoked_device_cannot_read_existing_conversation(environment):
    core, auth, security = environment
    session = core.open_aliz_communication(auth)
    turn = session.submit_text('Kérdés')
    security.revoke_device('macos:fixture', 'fixture revocation')
    with pytest.raises(PermissionError):
        session.turn(turn.source.request_id)
