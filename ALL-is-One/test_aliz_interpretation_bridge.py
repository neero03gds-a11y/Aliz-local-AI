"""Deferred offline checks. No live provider, credentials or network permitted."""
from dataclasses import replace
from datetime import datetime, timezone
import json
import socket

import pytest

from Core.ai_interaction import AIInteractionResponse, ContentOrigin, InteractionStatus
from Core.core import Core
from Core.language_interpretation import LanguageInterpretationBridge
from Language.contracts import InputFinality, InputModality
from test_aliz_domain_scaffold import constitution, runtime
from test_aliz_provider_interpretation import source, valid_payload


@pytest.fixture(autouse=True)
def deny_network(monkeypatch):
    def denied(*args, **kwargs):
        raise AssertionError('Network is forbidden in interpretation bridge checks.')
    for name in ('connect', 'connect_ex', 'sendto', 'sendmsg'):
        if hasattr(socket.socket, name):
            monkeypatch.setattr(socket.socket, name, denied)
    monkeypatch.setattr(socket, 'create_connection', denied)
    monkeypatch.setattr(socket, 'getaddrinfo', denied)


def fixture_exchange():
    inp = source()
    bridge = LanguageInterpretationBridge()
    request = bridge.prepare(inp, provider_id='offline-fixture', model='fixture')
    response = AIInteractionResponse(
        request.id, request.provider_id, request.model, request.purpose,
        InteractionStatus.SUCCESS, datetime.now(timezone.utc),
        json.dumps(valid_payload(inp)), ContentOrigin.AI_GENERATED)
    return bridge, inp, request, response


def test_local_response_feeds_all_six_stages_without_authority():
    bridge, inp, request, response = fixture_exchange()
    result = bridge.consume(inp, request, response)
    assert result.status == 'candidate'
    assert len(result.pipeline.stages) == 6
    assert not result.pipeline.actionable and not result.pipeline.canonical
    assert result.diagnostic()['api_calls_by_bridge'] == 0
    assert not result.diagnostic()['provider_origin_authenticated']


@pytest.mark.parametrize('field,value', [('interaction_id', 'wrong'), ('model', 'wrong'), ('provider_id', 'wrong')])
def test_response_binding_mismatch_rejected(field, value):
    bridge, inp, request, response = fixture_exchange()
    with pytest.raises(ValueError, match='binding mismatch'):
        bridge.consume(inp, request, replace(response, **{field: value}))


def test_altered_prompt_and_source_rejected():
    bridge, inp, request, response = fixture_exchange()
    with pytest.raises(ValueError, match='binding mismatch'):
        bridge.consume(inp, replace(request, user_text='different'), response)
    with pytest.raises(ValueError, match='binding mismatch'):
        bridge.consume(replace(inp, text='different'), request, response)


def test_malformed_and_denied_response_never_yields_candidates():
    bridge, inp, request, response = fixture_exchange()
    invalid = bridge.consume(inp, request, replace(response, content='not JSON'))
    assert invalid.status == 'invalid_response' and invalid.pipeline is None
    denied = replace(response, status=InteractionStatus.REMOTE_TRANSMISSION_DENIED,
                     content=None, content_origin=None)
    result = bridge.consume(inp, request, denied)
    assert result.status == 'provider_remote_transmission_denied' and result.pipeline is None


def test_partial_speech_cannot_be_prepared():
    bridge, inp, _, _ = fixture_exchange()
    with pytest.raises(ValueError, match='final speech'):
        bridge.prepare(replace(inp, modality=InputModality.VOICE_TRANSCRIPT, finality=InputFinality.PARTIAL),
                       provider_id='offline-fixture', model='fixture')


def test_core_wrapper_is_local_and_stopped_core_rejects(tmp_path, monkeypatch):
    bridge, inp, _, response = fixture_exchange()
    core = Core(constitution(tmp_path))
    def forbidden(*args, **kwargs):
        raise AssertionError('No AI interaction may be initiated by this bridge.')
    monkeypatch.setattr(core._ai_interactions, 'interact', forbidden)
    core.start(runtime())
    try:
        request = core.prepare_language_interpretation(inp, provider_id='offline-fixture', model='fixture')
        result = core.consume_language_interpretation(inp, request, response)
        assert len(result.pipeline.stages) == 6
    finally:
        core.stop()
    with pytest.raises(RuntimeError, match='READY'):
        core.consume_language_interpretation(inp, request, response)
