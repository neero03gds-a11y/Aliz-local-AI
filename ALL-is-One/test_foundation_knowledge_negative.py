import pytest

from Core.foundation_knowledge_negative import (
    FoundationKnowledgeNegativeService, NegativeKnowledgeAssertion, NegativeKnowledgeReason,
)


def test_negative_matrix_preserves_unknown_and_cannot_grant_authority() -> None:
    assertion = NegativeKnowledgeAssertion("capability:file", NegativeKnowledgeReason.CAPABILITY_NOT_OPERATIONAL, ("e1",), "knowledge.not_operational")
    result = FoundationKnowledgeNegativeService().matrix((assertion,))
    assert result["grants_authority"] is False
    assert result["changes_truth_status"] is False
    assert result["execution_enabled"] is False


def test_negative_matrix_rejects_duplicate_subject_reason() -> None:
    assertion = NegativeKnowledgeAssertion("subject", NegativeKnowledgeReason.NO_FRESH_EVIDENCE, (), "unknown")
    with pytest.raises(ValueError, match="unique"):
        FoundationKnowledgeNegativeService().matrix((assertion, assertion))
