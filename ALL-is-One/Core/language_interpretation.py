"""Local request/response bridge. No provider, transport, storage or execution I/O.

The caller displays the prepared request and uses Core.interact_ai separately,
with the existing transmission approval. Supplied responses remain untrusted
claims: matching identifiers and schema do not authenticate their origin.
"""
from __future__ import annotations

from dataclasses import dataclass

from Core.ai_interaction import (
    AIInteractionRequest, AIInteractionResponse, ContentOrigin,
    InteractionPurpose, InteractionStatus,
)
from Language.contracts import InputFinality, InputModality, StructuredLanguageInput
from Language.Input.Normalization import normalize
from Language.Multilingual.contracts import MultilingualInput
from Language.Runtime.interpretation import (
    RecordedInterpretationAdapter, build_interpretation_prompt,
    interpretation_source_digest, parse_interpretation_response,
)
from Language.Runtime.pipeline import LanguagePipeline, PipelineResult


@dataclass(frozen=True, slots=True)
class LanguageInterpretationResult:
    request_id: str
    provider_id: str
    model: str
    status: str
    pipeline: PipelineResult | None = None

    def diagnostic(self) -> dict[str, object]:
        return {
            'request_id': self.request_id, 'provider_id': self.provider_id,
            'model': self.model, 'status': self.status,
            'pipeline': dict(self.pipeline.diagnostic()) if self.pipeline else None,
            'provider_origin_authenticated': False,
            'semantic_understanding_verified': False,
            'actionable': False, 'canonical': False,
            'api_calls_by_bridge': 0,
        }


class LanguageInterpretationBridge:
    """Stateless processing of an explicitly supplied, bounded response."""

    @staticmethod
    def prepare(source: StructuredLanguageInput, *, provider_id: str,
                model: str, language: str = 'hu') -> AIInteractionRequest:
        if not isinstance(source, StructuredLanguageInput):
            raise TypeError('Structured language input required.')
        if source.modality is not InputModality.TEXT and source.finality is not InputFinality.FINAL:
            raise ValueError('Only final speech transcripts may be interpreted.')
        return AIInteractionRequest(
            provider_id, model, build_interpretation_prompt(source, language=language),
            InteractionPurpose.ANALYZE, id=source.request_id,
            requested_at=source.requested_at or source.created_at,
        )

    def consume(self, source: StructuredLanguageInput, request: AIInteractionRequest,
                response: AIInteractionResponse, *, language: str = 'hu') -> LanguageInterpretationResult:
        if not isinstance(request, AIInteractionRequest) or not isinstance(response, AIInteractionResponse):
            raise TypeError('Typed AI request and response required.')
        expected = self.prepare(source, provider_id=request.provider_id, model=request.model, language=language)
        if (request.id != expected.id or request.purpose is not InteractionPurpose.ANALYZE
                or request.user_text != expected.user_text
                or response.interaction_id != request.id
                or response.provider_id != request.provider_id or response.model != request.model
                or response.purpose is not request.purpose):
            raise ValueError('Language interpretation request/response binding mismatch.')
        if response.status is not InteractionStatus.SUCCESS:
            return LanguageInterpretationResult(request.id, request.provider_id, request.model,
                                                'provider_' + response.status.value)
        if response.content_origin is not ContentOrigin.AI_GENERATED:
            raise ValueError('Explicit AI-generated provenance required.')
        try:
            stages = parse_interpretation_response(source, response.content, language=language)
        except (TypeError, ValueError):
            # Do not expose provider content or exception text through diagnostics.
            return LanguageInterpretationResult(request.id, request.provider_id, request.model,
                                                'invalid_response')
        digest = interpretation_source_digest(source)
        pipeline = LanguagePipeline({
            stage.stage: RecordedInterpretationAdapter(stage.stage, stage, digest)
            for stage in stages
        })
        pipeline.start()
        try:
            result = pipeline.run(source, languages=MultilingualInput(
                source.input_id, len(normalize(source).text), default_language=language))
        finally:
            pipeline.stop()
        return LanguageInterpretationResult(request.id, request.provider_id, request.model,
                                            result.status.value, result)
