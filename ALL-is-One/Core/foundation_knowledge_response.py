"""Deterministic local response composition from Foundation Knowledge."""

from __future__ import annotations

from Core.foundation_knowledge_cognition import FoundationKnowledgeCognitionBridge
from Core.foundation_knowledge_service import FoundationKnowledgeService
from Core.response_composition import ComposedResponse, ResponseCompositionService, ResponseLanguage, ResponseLanguageProfile


class FoundationKnowledgeResponseService:
    def __init__(self, knowledge: FoundationKnowledgeService) -> None:
        self._knowledge = knowledge
        self._bridge = FoundationKnowledgeCognitionBridge()
        self._responses = ResponseCompositionService()

    def respond(self, knowledge_id: str, *, locale: str = "hu") -> ComposedResponse:
        item = self._knowledge.get(knowledge_id)
        if item is None:
            raise KeyError(knowledge_id)
        language = ResponseLanguage.HUNGARIAN if locale == "hu" else ResponseLanguage.ENGLISH
        statement = self._bridge.statement(item, locale=locale)
        return self._responses.compose((statement,), profile=ResponseLanguageProfile(language=language))
