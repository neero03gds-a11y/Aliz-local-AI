"""Deferred checks: fixture data only, no AI dispatch, audio or live network.

Written with step 4; deliberately not executed in the implementation session.
"""
from dataclasses import replace
import pytest

from Language.Generation import (
    ContentResponsePlan, MeaningFact, ResponseMeaning, MeaningVerdict,
    RoundTripReading, compare_meaning, deterministic_fallback, realize_controlled,
)
from Language.Generation.Planning.meaning import text_digest
from Language.Input.Speech import SpeechState
from test_aliz_interpretation_bridge import deny_network
from test_aliz_communication import environment


def content():
    return ResponseMeaning('inform', 'report_user_claim', (
        MeaningFact('weather', 'esik', references=('hely:otthon',), numbers=('2 mm',),
                    times=('2026-10-08',), certainty='reported', sources=('user:report',),
                    conditions=('ha a mérés helyes',)),))


def reading_for(plan, text, meaning):
    return RoundTripReading(plan.plan_id, plan.content_digest, text_digest(text), meaning, 'offline_fixture')


@pytest.mark.parametrize('field,value,kind', [
    ('predicate', 'süt a nap', 'predicate_shift'),
    ('references', ('hely:máshol',), 'changed_reference'),
    ('numbers', ('20 mm',), 'changed_number'),
    ('times', ('2026-10-09',), 'changed_time'),
    ('negated', True, 'negation_flip'),
    ('certainty', 'certain', 'certainty_shift'),
    ('truth_status', 'verified', 'truth_status_shift'),
    ('sources', (), 'source_attribution_shift'),
    ('conditions', (), 'condition_shift'),
    ('logical_links', ('ezért:árvíz',), 'logical_link_shift'),
])
def test_meaning_fact_drift_rejected(field, value, kind):
    plan = ContentResponsePlan('request', content())
    altered = replace(plan.meaning, facts=(replace(plan.meaning.facts[0], **{field: value}),))
    result = compare_meaning(plan, 'Megváltozott szöveg.', reading_for(plan, 'Megváltozott szöveg.', altered))
    assert result.verdict is MeaningVerdict.MISMATCH
    assert kind in result.diagnostic()['difference_kinds']


@pytest.mark.parametrize('field,value,kind', [
    ('response_type', 'command', 'response_type_shift'),
    ('communicative_function', 'confirm_truth', 'intent_shift'),
    ('action_status', 'completed', 'action_status_shift'),
    ('approval_status', 'granted', 'approval_status_shift'),
    ('language', 'en', 'language_shift'),
    ('required_phrasing', ('biztosan',), 'phrasing_constraint_shift'),
    ('forbidden_additions', (), 'forbidden_constraint_shift'),
])
def test_plan_constraints_cannot_shift(field, value, kind):
    plan = ContentResponsePlan('request', content())
    altered = replace(plan.meaning, **{field: value})
    result = compare_meaning(plan, 'Más válasz.', reading_for(plan, 'Más válasz.', altered))
    assert kind in result.diagnostic()['difference_kinds']


def test_added_missing_facts_and_untrusted_matching_claims():
    plan = ContentResponsePlan('request', content())
    altered = replace(plan.meaning, facts=(MeaningFact('different', 'más állítás'),))
    result = compare_meaning(plan, 'Más.', reading_for(plan, 'Más.', altered))
    assert set(result.diagnostic()['difference_kinds']) == {'added_fact', 'missing_fact'}
    candidate = 'Biztosan esik, végrehajtottam a műveletet.'
    matching_claims = reading_for(plan, candidate, plan.meaning)
    result = realize_controlled(plan, candidate_text=candidate, reading=matching_claims)
    assert result.comparison.verdict is MeaningVerdict.CLAIMS_MATCH
    assert result.plan.text == deterministic_fallback(plan)
    assert result.plan.text != candidate
    assert not result.diagnostic()['meaning_diff']['semantic_understanding_verified']


def test_missing_round_trip_and_exact_surface_are_distinguished():
    plan = ContentResponsePlan('request', content())
    strict = realize_controlled(plan)
    changed = realize_controlled(plan, candidate_text='Új állítás.')
    exact = realize_controlled(plan, candidate_text=strict.plan.text)
    assert strict.route == 'strict_content_display'
    assert changed.route == 'fallback_unverified_or_changed_surface'
    assert exact.route == 'exact_content_display'
    assert changed.comparison.verdict is MeaningVerdict.UNASSESSED
    assert all(r.diagnostic()['api_calls'] == 0 for r in (strict, changed, exact))


@pytest.mark.parametrize('field,value', [('plan_id', 'other'), ('content_digest', '0' * 64),
                                        ('candidate_digest', '0' * 64)])
def test_replayed_or_rebound_reading_rejected(field, value):
    plan = ContentResponsePlan('request', content())
    reading = replace(reading_for(plan, 'Szöveg.', plan.meaning), **{field: value})
    with pytest.raises(ValueError, match='does not match'):
        realize_controlled(plan, candidate_text='Szöveg.', reading=reading)


def test_frozen_turn_cannot_bypass_gate_and_speech_uses_selected_output(environment):
    core, auth, _ = environment
    session = core.open_aliz_communication(auth)
    turn = session.submit_text('Milyen az idő?')
    plan = session.plan_reply_content(turn.source.request_id, content())
    with pytest.raises(ValueError, match='controlled generation gate'):
        session.record_reply(turn.source.request_id, text='Biztosan esik.', origin='fixture')
    result = session.record_controlled_reply(turn.source.request_id, content_plan_id=plan.plan_id,
                                             candidate_text='Biztosan esik.')
    session.speech_transition(SpeechState.ACTIVE)
    delivery = session.plan_speech_reply(turn.source.request_id)
    assert delivery.plan_id == result.plan.plan_id
    assert session.turn(turn.source.request_id).reply.text == deterministic_fallback(plan)


def test_dialogue_change_invalidates_old_content_plan(environment):
    core, auth, _ = environment
    session = core.open_aliz_communication(auth)
    turn = session.submit_text('Milyen az idő?')
    plan = session.plan_reply_content(turn.source.request_id, content())
    session.set_field(turn.source.request_id, name='hely', value='Budapest',
                      expected_revision=turn.dialogue.revision)
    with pytest.raises(ValueError, match='frozen content plan'):
        session.record_controlled_reply(turn.source.request_id, content_plan_id=plan.plan_id)


def test_restricted_core_cannot_generate_content(environment):
    core, auth, _ = environment
    plan = core.plan_response_content(request_id='fixture', meaning=content())
    core.restrict_local_session('offline fixture restriction')
    with pytest.raises(RuntimeError, match='restricted'):
        core.realize_response_content(plan)
