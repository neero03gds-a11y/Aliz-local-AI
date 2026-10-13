"""Injected fixture adapters test framework contracts, not NLP competence."""
from dataclasses import FrozenInstanceError, replace
from datetime import datetime, timezone
from threading import Event, Thread
import pytest
from Language import (LanguageDomain, InputModality, StructuredLanguageInput, StageName,
    ProcessingStatus, StageResult, LanguageCandidate, TextSpan, CancellationToken,
    DialogueField, OpenQuestion, LanguagePreference, LanguageScope, LanguageSpan,
    MultilingualInput, Transcript, TranscriptFinality, SpeechState,
    ResponseDelivery, DeliveryStatus)
from Language.Input.Normalization import normalize, MAX_INPUT_CHARACTERS
from Language.Generation.MeaningDiff import SurfaceVerdict
from Language.Learning import LanguageLearningExample

NOW = datetime(2026, 10, 8, tzinfo=timezone.utc)


def source(text='  Ne töröld a fájlt!  ', session='session-1'):
    return StructuredLanguageInput('request-1', 'test', InputModality.TEXT, text, session, created_at=NOW, requested_at=NOW)


def domain(adapters=None):
    service = LanguageDomain(adapters=adapters)
    service.start()
    return service


class FakeAdapter:
    def __init__(self, stage, calls, ambiguous=False):
        self.stage, self.calls, self.ambiguous = stage, calls, ambiguous

    def analyze(self, request):
        self.calls.append((self.stage, tuple(r.stage for r in request.previous)))
        upstream = tuple(c.candidate_id for r in request.previous for c in r.candidates)
        items = [LanguageCandidate(self.stage.value + '-1', 'fixture', 'fake result', ('fake',), TextSpan(0, 1), 0.5, upstream[-1:])]
        if self.ambiguous:
            items.append(LanguageCandidate(self.stage.value + '-2', 'fixture', 'alternative', ('fake',)))
        return StageResult(request.input.source.input_id, self.stage, ProcessingStatus.AMBIGUOUS if self.ambiguous else ProcessingStatus.CANDIDATE, items)


@pytest.mark.parametrize('text', ['  o\u030b nem!  ', 'a\u0315\u0300', '\u1100\u1161\u11a8', 'C++ /tmp/Alíz.py', 'ŐŐŐ nem', '\u0301\u0327'])
def test_nfc_preserves_raw_and_canonical_cluster_spans(text):
    original = source(text)
    result = normalize(original)
    assert result.source is original and result.source.text == text
    assert normalize(replace(original, text=result.text)).text == result.text
    for token in result.tokens:
        assert result.text[token.normalized.start:token.normalized.end] == token.text
        assert 0 <= token.raw.start < token.raw.end <= len(text)
    if text == 'a\u0315\u0300':
        assert result.tokens[0].raw == TextSpan(0, 3)


def test_normalization_is_bounded_immutable_and_rejects_forged_surface():
    result = normalize(source('a b'))
    with pytest.raises(FrozenInstanceError):
        result.tokens[0].text = 'different'
    with pytest.raises(ValueError):
        normalize(source('x' * (MAX_INPUT_CHARACTERS + 1)))
    with pytest.raises(ValueError):
        replace(result, text='rewritten')


def test_default_pipeline_is_honest_and_does_not_retain_text():
    service, inp = domain(), source()
    result = service.process_input(inp)
    assert result.input.source is inp
    assert result.stages[0].status is ProcessingStatus.UNAVAILABLE
    assert all(r.status is ProcessingStatus.BLOCKED for r in result.stages[1:])
    assert not result.actionable and not result.canonical
    assert not result.diagnostic()['semantic_understanding_verified']
    assert inp.text not in repr(result.diagnostic())
    assert service.snapshot.pipeline_completed_count == 1
    assert not service.snapshot.retains_content


def test_injected_stage_order_single_calls_and_preserved_alternatives():
    calls = []
    service = domain({s: FakeAdapter(s, calls, True) for s in StageName})
    result = service.process_input(source())
    assert [c[0] for c in calls] == list(StageName)
    assert result.status is ProcessingStatus.AMBIGUOUS
    assert len(result.uncertainty) == 6
    assert all(len(r.candidates) == 2 for r in result.stages)
    assert all(not c.canonical and not c.actionable for r in result.stages for c in r.candidates)
    assert all(c[1] == tuple(list(StageName)[:i]) for i, c in enumerate(calls))


@pytest.mark.parametrize('defect', ['input', 'stage', 'span', 'reference', 'exception'])
def test_bad_adapter_fails_closed_and_does_not_leak_exception(defect):
    class Bad:
        stage = StageName.MORPHOLOGY
        def analyze(self, request):
            if defect == 'exception':
                raise RuntimeError('private-secret')
            item = LanguageCandidate('bad', 'fake', 'private-secret', ('fake',), TextSpan(0, 999) if defect == 'span' else None, references=('nonexistent',) if defect == 'reference' else ())
            return StageResult('wrong' if defect == 'input' else request.input.source.input_id, StageName.SYNTAX if defect == 'stage' else self.stage, ProcessingStatus.CANDIDATE, (item,))
    result = domain({StageName.MORPHOLOGY: Bad()}).process_input(source())
    assert result.status is ProcessingStatus.FAILED
    assert not result.stages[0].candidates
    assert all(r.status is ProcessingStatus.BLOCKED for r in result.stages[1:])
    assert 'private-secret' not in repr(result.diagnostic())


def test_strict_candidate_contracts_and_adapter_registration():
    with pytest.raises(ValueError):
        LanguageDomain(adapters={'morphology': FakeAdapter(StageName.MORPHOLOGY, [])})
    with pytest.raises(ValueError):
        LanguageCandidate('c', 'fixture', 'value', ('fake',), confidence=True)
    with pytest.raises(ValueError):
        StageResult('input', StageName.MORPHOLOGY, ProcessingStatus.AMBIGUOUS)
    backing = ['origin']
    item = LanguageCandidate('c', 'fixture', 'value', backing)
    backing.append('mutated')
    assert item.provenance == ('origin',)


def test_cancelled_input_calls_no_adapter():
    calls, token = [], CancellationToken()
    token.cancel()
    service = domain({s: FakeAdapter(s, calls) for s in StageName})
    result = service.process_input(source(), cancellation=token)
    assert not calls and result.status is ProcessingStatus.CANCELLED
    assert service.snapshot.pipeline_completed_count == 0


@pytest.mark.parametrize('kind', ['external', 'stop_restart'])
def test_cancellation_drops_late_output_and_adapter_observes_cancel(kind):
    entered, release, observed = Event(), Event(), []
    class Waiting:
        stage = StageName.MORPHOLOGY
        def analyze(self, request):
            entered.set()
            assert release.wait(5)
            observed.append(request.cancellation.cancelled)
            return StageResult(request.input.source.input_id, self.stage, ProcessingStatus.CANDIDATE, (LanguageCandidate('late', 'fixture', 'late', ('fake',)),))
    service, token, results = domain({StageName.MORPHOLOGY: Waiting()}), CancellationToken(), []
    thread = Thread(target=lambda: results.append(service.process_input(source(), cancellation=token)))
    thread.start()
    assert entered.wait(5)
    if kind == 'external':
        token.cancel()
    else:
        service.stop()
        service.start()
    release.set()
    thread.join(5)
    assert not thread.is_alive() and observed == [True]
    assert results[0].status is ProcessingStatus.CANCELLED
    assert all(not r.candidates for r in results[0].stages)
    assert service.pipeline_diagnostic()['active_count'] == 0
    assert service.snapshot.pipeline_completed_count == 0


def test_dialogue_targeted_repair_stale_revision_and_session_isolation():
    service = domain()
    dialogue = service.dialogue
    state = dialogue.open('session-1')
    first = dialogue.put_field('session-1', DialogueField('recipient', 'Peter', 'i1', ('plan-1',)), expected_revision=state.revision)
    state = dialogue.ask('session-1', OpenQuestion('q', 'recipient', 'i2'), expected_revision=first.state.revision)
    with pytest.raises(ValueError):
        dialogue.answer('session-1', 'q', DialogueField('wrong', 'Janos', 'i3'), expected_revision=state.revision)
    repaired = dialogue.answer('session-1', 'q', DialogueField('recipient', 'Janos', 'i3'), expected_revision=state.revision)
    assert repaired.invalidated_dependencies == ('plan-1',) and not repaired.state.questions
    assert first.state.fields[0].value == 'Peter'
    with pytest.raises(ValueError, match='Stale'):
        dialogue.put_field('session-1', DialogueField('recipient', 'Wrong', 'i4'), expected_revision=state.revision)
    assert service.snapshot.retains_content
    with pytest.raises(ValueError):
        service.process_input(source(session='other'), context=repaired.state)
    service.stop()
    assert service.snapshot.dialogue_session_count == 0
    service.start()
    with pytest.raises(KeyError):
        dialogue.get('session-1')


def test_bounded_clarification_retry_and_dialogue_capacity():
    dialogue = domain().dialogue
    state = dialogue.open('s')
    state = dialogue.ask('s', OpenQuestion('q', 'target', 'i'), expected_revision=state.revision)
    for _ in range(3):
        state = dialogue.retry('s', 'q', expected_revision=state.revision)
    with pytest.raises(ValueError):
        dialogue.retry('s', 'q', expected_revision=state.revision)
    assert dialogue.get('s') == state
    for i in range(dialogue.MAX_SESSIONS - 1):
        dialogue.open(f's-{i}')
    with pytest.raises(ValueError):
        dialogue.open('overflow')


def active_speech():
    service = domain()
    service.speech.open('s')
    service.speech.transition('s', SpeechState.ACTIVE)
    return service, service.speech


def test_partial_final_transcript_revision_and_once_only_drain():
    service, speech = active_speech()
    partial = Transcript('s', 'seg', 1, '  Ne torold ', TranscriptFinality.PARTIAL, NOW, 'asr')
    speech.submit(partial)
    with pytest.raises(ValueError):
        speech.take_final('s', 'seg', request_id='request')
    final = replace(partial, revision=2, text='  Ne töröld! ', finality=TranscriptFinality.FINAL)
    speech.submit(final)
    with pytest.raises(ValueError):
        speech.submit(replace(final, revision=3))
    result = speech.take_final('s', 'seg', request_id='request')
    assert (result.text, result.source, result.requested_at, result.input_id, result.conversation_id) == (final.text, 'asr', NOW, 'seg', 's')
    with pytest.raises(KeyError):
        speech.take_final('s', 'seg', request_id='again')
    with pytest.raises(ValueError):
        speech.submit(partial)
    speech.transition('s', SpeechState.STOPPED)
    with pytest.raises(ValueError):
        speech.transition('s', SpeechState.ACTIVE)


def test_delivery_interrupt_never_claims_full_playback():
    service, speech = active_speech()
    speech.plan_delivery(ResponseDelivery('d', 's', 'plan', 20))
    speech.report_delivery('d', 5)
    result = speech.interrupt('d')
    assert result.status is DeliveryStatus.INTERRUPTED and result.delivered_characters == 5
    assert not result.independently_verified
    with pytest.raises(ValueError):
        speech.report_delivery('d', 20, finished=True)
    speech.plan_delivery(ResponseDelivery('d2', 's', 'plan2', 10))
    with pytest.raises(ValueError):
        speech.report_delivery('d2', 5, finished=True)
    speech.transition('s', SpeechState.PAUSED)
    assert speech.delivery('d2').status is DeliveryStatus.INTERRUPTED
    service.stop()
    assert speech.diagnostic()['retained_transcript_count'] == 0


def test_surface_verification_does_not_claim_truth_or_semantics():
    service = domain()
    plan, legacy = service.prepare_response(request_id='r', text='Nem hajtottam végre.', origin='core')
    exact = service.verify_response(plan, expected_text=plan.text)
    changed = service.verify_response(plan, expected_text='Végrehajtottam.')
    assert exact.verdict is SurfaceVerdict.EXACT and changed.verdict is SurfaceVerdict.CHANGED
    assert not exact.semantics_verified and not exact.factual_truth_verified
    assert legacy.diagnostic()['verified'] is False
    assert plan.diagnostic()['delivery_status'] == 'not_tracked'


def test_explicit_multilingual_scope_and_nonoverlapping_spans():
    pref = LanguagePreference('hu-HU', LanguageScope.TURN, 'i', 'i')
    assert pref.applies_to(LanguageScope.TURN, 'i') and not pref.applies_to(LanguageScope.USER, 'i')
    inp = source('Hello világ')
    spans = [LanguageSpan(TextSpan(0, 5), 'en'), LanguageSpan(TextSpan(6, 11), 'hu')]
    languages = MultilingualInput(inp.input_id, 11, spans)
    spans.clear()
    assert len(languages.spans) == 2
    domain().process_input(inp, languages=languages)
    with pytest.raises(ValueError):
        domain().process_input(inp, languages=replace(languages, input_id='wrong'))
    with pytest.raises(ValueError):
        MultilingualInput('i', 10, (LanguageSpan(TextSpan(0, 6), 'en'), LanguageSpan(TextSpan(5, 8), 'hu')))


def test_learning_scoped_candidate_and_neural_default_unavailable():
    example = LanguageLearningExample('e', 'i', LanguageScope.USER, 'user', ['candidate'], ['teacher'])
    assert example.expected_candidate_ids == ('candidate',) and example.review_required and not example.canonical
    diagnostic = domain().pipeline_diagnostic()
    assert diagnostic['default_backend'] == 'awaiting_knowledge_or_provider' and diagnostic['registered_adapter_count'] == 0


def test_pipeline_blocks_unknown_and_partial_voice_before_any_stage():
    from Language import InputFinality
    calls = []
    service = domain({s: FakeAdapter(s, calls) for s in StageName})
    for finality in (None, InputFinality.UNKNOWN, InputFinality.PARTIAL):
        inp = replace(source(), modality=InputModality.VOICE_TRANSCRIPT, finality=finality)
        result = service.process_input(inp)
        assert result.status is ProcessingStatus.BLOCKED
        assert all(r.reason == 'transcript_not_final' for r in result.stages)
    assert not calls
    final = replace(source(), modality=InputModality.VOICE_TRANSCRIPT, finality=InputFinality.FINAL)
    assert service.process_input(final).status is ProcessingStatus.CANDIDATE
    assert len(calls) == 6


def test_forged_raw_token_span_and_aggregate_status_are_rejected():
    inp = normalize(source('alpha beta'))
    bad = replace(inp.tokens[0], raw=TextSpan(6, 10))
    with pytest.raises(ValueError, match='alignment'):
        replace(inp, tokens=(bad,) + inp.tokens[1:])
    result = domain().process_input(source())
    with pytest.raises(ValueError, match='aggregate'):
        replace(result, status=ProcessingStatus.CANDIDATE)


def test_reaffirming_dialogue_value_keeps_dependencies_for_later_correction():
    dialogue = domain().dialogue
    state = dialogue.open('s')
    state = dialogue.put_field('s', DialogueField('target', 'old', 'i1', ('plan',)), expected_revision=state.revision).state
    state = dialogue.put_field('s', DialogueField('target', 'old', 'i2'), expected_revision=state.revision).state
    repaired = dialogue.put_field('s', DialogueField('target', 'new', 'i3'), expected_revision=state.revision)
    assert repaired.invalidated_dependencies == ('plan',)
