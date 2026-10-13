"""Typed, transient knowledge staging. Reviewed candidates are never canonical.

No loader or persistence authority lives here. License permissions are declared
resource constraints, not a legal assessment. Source bytes are supplied explicitly.
"""
from __future__ import annotations

from dataclasses import dataclass, field, replace
from enum import StrEnum
from hashlib import sha256
from types import MappingProxyType
from typing import Callable, Mapping, Protocol

from Knowledge.state import StoragePort, assert_acyclic, envelope, unpack


def text(value: str, label: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{label} must be a non-blank string.")


@dataclass(frozen=True, slots=True)
class AccessScope:
    owner_id: str
    project_id: str | None

    def __post_init__(self) -> None:
        text(self.owner_id, "Owner")
        if self.project_id is not None:
            text(self.project_id, "Project")


class ResourceUse(StrEnum):
    REFERENCE = "reference"
    TRAINING = "training"
    EVALUATION = "evaluation"
    DISTRIBUTION = "distribution"


@dataclass(frozen=True, slots=True)
class SourceStamp:
    source_id: str
    version: str
    content_sha256: str
    license_reference: str
    allowed_uses: tuple[ResourceUse, ...]

    def __post_init__(self) -> None:
        for value in (self.source_id, self.version, self.license_reference):
            text(value, "Source metadata")
        if len(self.content_sha256) != 64 or any(c not in "0123456789abcdef" for c in self.content_sha256):
            raise ValueError("Source requires a lowercase SHA-256 digest.")
        if not isinstance(self.allowed_uses, tuple) or not self.allowed_uses or any(not isinstance(x, ResourceUse) for x in self.allowed_uses):
            raise ValueError("Declared resource uses must be a nonempty typed tuple.")

    @property
    def key(self) -> tuple[str, str]:
        return self.source_id, self.version


class ResourcePolicy(Protocol):
    """Optional external resource registry; called before candidate validation."""
    def allows(self, source: SourceStamp, purpose: ResourceUse) -> bool: ...


@dataclass(frozen=True, slots=True)
class KnowledgeClaim:
    subject: str
    predicate: str
    value: str

    def __post_init__(self) -> None:
        for value in (self.subject, self.predicate, self.value):
            text(value, "Claim")


@dataclass(frozen=True, slots=True)
class Concept:
    concept_id: str
    definition: str
    domain: str

    def __post_init__(self) -> None:
        for value in (self.concept_id, self.definition, self.domain):
            text(value, "Concept")


class RelationKind(StrEnum):
    EQUIVALENT = "equivalent"
    NEAR_SYNONYM = "near_synonym"
    ANTONYM = "antonym"
    BROADER = "broader"
    NARROWER = "narrower"
    PART_OF = "part_of"
    RELATED = "related"
    ENTAILS = "entails"


@dataclass(frozen=True, slots=True)
class SemanticRelation:
    source_record: str
    target_record: str
    kind: RelationKind
    context: str

    def __post_init__(self) -> None:
        for value in (self.source_record, self.target_record, self.context):
            text(value, "Relation")
        if self.source_record == self.target_record or not isinstance(self.kind, RelationKind):
            raise ValueError("Relations require distinct endpoints and a declared relation kind.")


@dataclass(frozen=True, slots=True)
class Lexeme:
    language: str
    lemma: str
    part_of_speech: str

    def __post_init__(self) -> None:
        for value in (self.language, self.lemma, self.part_of_speech):
            text(value, "Lexeme")


@dataclass(frozen=True, slots=True)
class Sense:
    lexeme_record: str
    concept_record: str
    definition: str
    usage_context: str

    def __post_init__(self) -> None:
        for value in (self.lexeme_record, self.concept_record, self.definition, self.usage_context):
            text(value, "Sense")


KnowledgePayload = KnowledgeClaim | Concept | SemanticRelation | Lexeme | Sense


class CandidateState(StrEnum):
    STAGED = "staged"
    VALIDATED = "validated"
    REVIEWED = "reviewed"
    REJECTED = "rejected"
    REVOKED = "revoked"


@dataclass(frozen=True, slots=True)
class KnowledgeCandidate:
    record_id: str
    version: str
    scope: AccessScope
    payload: KnowledgePayload
    sources: tuple[SourceStamp, ...]
    proposed_by: str
    dependencies: tuple[str, ...] = ()
    state: CandidateState = CandidateState.STAGED
    validation_errors: tuple[str, ...] = ()
    reviewed_by: str | None = None
    review_reason: str | None = None
    validation_purpose: ResourceUse | None = None
    canonical: bool = field(default=False, init=False)

    def __post_init__(self) -> None:
        for value in (self.record_id, self.version, self.proposed_by):
            text(value, "Candidate metadata")
        if not isinstance(self.scope, AccessScope) or not isinstance(self.payload, (KnowledgeClaim, Concept, SemanticRelation, Lexeme, Sense)):
            raise ValueError("Typed scope and knowledge payload required.")
        if not isinstance(self.sources, tuple) or not self.sources or any(not isinstance(x, SourceStamp) for x in self.sources):
            raise ValueError("Knowledge candidates require typed source stamps.")
        if not isinstance(self.dependencies, tuple) or any(not isinstance(x, str) or not x.strip() for x in self.dependencies):
            raise ValueError("Dependencies must be immutable record identifiers.")
        if self.record_id in self.dependencies or len(set(self.dependencies)) != len(self.dependencies):
            raise ValueError("Self and duplicate dependencies are forbidden.")
        if not isinstance(self.state, CandidateState):
            raise ValueError("Unknown candidate state.")
        if not isinstance(self.validation_errors, tuple) or any(not isinstance(e, str) or not e.strip() for e in self.validation_errors):
            raise ValueError("Validation errors must be immutable labels.")
        for value in (self.reviewed_by, self.review_reason):
            if value is not None:
                text(value, "Review metadata")
        if self.validation_purpose is not None and not isinstance(self.validation_purpose, ResourceUse):
            raise ValueError("Invalid validation purpose.")


class KnowledgeRegistry:
    """Owner/project isolated staging registry with transitive invalidation."""

    def __init__(self, require_ready: Callable[[], None], resource_policy: ResourcePolicy | None = None) -> None:
        self._guard = require_ready
        self._policy = resource_policy
        self._records: dict[str, KnowledgeCandidate] = {}
        self._sources: dict[tuple[str, str], SourceStamp] = {}
        self._revoked_sources: set[tuple[str, str]] = set()
        self._revoked_fingerprints: set[str] = set()
        self._generation = 0

    @staticmethod
    def _source_fingerprint(key: tuple[str, str]) -> str:
        import json
        return sha256(json.dumps(key, separators=(',', ':'), ensure_ascii=False).encode()).hexdigest()

    def reset(self) -> None:
        self._generation += 1
        self._records.clear()
        self._sources.clear()
        self._revoked_sources.clear()
        self._revoked_fingerprints.clear()

    def register_source(self, source: SourceStamp, *, content: bytes) -> None:
        self._guard()
        if not isinstance(source, SourceStamp) or not isinstance(content, bytes):
            raise ValueError("Explicit source stamp and bytes required.")
        if sha256(content).hexdigest() != source.content_sha256:
            raise ValueError("Source content hash mismatch.")
        if source.key in self._revoked_sources or self._source_fingerprint(source.key) in self._revoked_fingerprints:
            raise ValueError("Revoked source versions cannot be reintroduced.")
        previous = self._sources.get(source.key)
        if previous is not None and previous != source:
            raise ValueError("A source version is immutable; register a new version.")
        self._sources[source.key] = source
        self._generation += 1

    def stage(self, candidate: KnowledgeCandidate) -> KnowledgeCandidate:
        self._guard()
        if not isinstance(candidate, KnowledgeCandidate) or candidate.state is not CandidateState.STAGED or candidate.reviewed_by is not None or candidate.validation_errors or candidate.review_reason is not None or candidate.validation_purpose is not None:
            raise ValueError("Only fresh staged candidates may enter the registry.")
        if candidate.record_id in self._records:
            raise ValueError("Record identifiers are immutable; use a new record for revisions.")
        deps = list(candidate.dependencies)
        if isinstance(candidate.payload, Sense):
            deps.extend((candidate.payload.lexeme_record, candidate.payload.concept_record))
        if isinstance(candidate.payload, SemanticRelation):
            deps.extend((candidate.payload.source_record, candidate.payload.target_record))
        candidate = replace(candidate, dependencies=tuple(dict.fromkeys(deps)))
        self._records[candidate.record_id] = candidate
        self._generation += 1
        return candidate

    def get(self, record_id: str, *, scope: AccessScope) -> KnowledgeCandidate | None:
        self._guard()
        record = self._records.get(record_id)
        return record if record is not None and record.scope == scope else None

    def query(self, *, scope: AccessScope, state: CandidateState | None = None, payload_type: type | None = None) -> tuple[KnowledgeCandidate, ...]:
        self._guard()
        return tuple(r for r in self._records.values() if r.scope == scope and (state is None or r.state is state) and (payload_type is None or isinstance(r.payload, payload_type)))

    def _require(self, record_id: str, scope: AccessScope) -> KnowledgeCandidate:
        record = self.get(record_id, scope=scope)
        if record is None:
            raise KeyError("No accessible knowledge candidate.")
        return record

    def _errors(self, record: KnowledgeCandidate, purpose: ResourceUse) -> tuple[str, ...]:
        errors = []
        for source in record.sources:
            if self._sources.get(source.key) != source or source.key in self._revoked_sources or self._source_fingerprint(source.key) in self._revoked_fingerprints:
                errors.append("unavailable_source")
            if purpose not in source.allowed_uses:
                errors.append("resource_use_not_allowed")
            if self._policy is not None:
                try:
                    permitted = self._policy.allows(source, purpose) is True
                except Exception:
                    permitted = False
                if not permitted:
                    errors.append("resource_policy_denied")
        for dep in record.dependencies:
            linked = self._records.get(dep)
            if linked is None or linked.scope != record.scope or linked.state is not CandidateState.REVIEWED:
                errors.append("dependency_not_reviewed_or_accessible")
        if isinstance(record.payload, Sense):
            for dep, expected in ((record.payload.lexeme_record, Lexeme), (record.payload.concept_record, Concept)):
                target = self._records.get(dep)
                if target is None or target.scope != record.scope or not isinstance(target.payload, expected):
                    errors.append("invalid_sense_target_type")
        if isinstance(record.payload, SemanticRelation):
            for dep in (record.payload.source_record, record.payload.target_record):
                target = self._records.get(dep)
                if target is None or target.scope != record.scope or not isinstance(target.payload, (Concept, Sense)):
                    errors.append("invalid_relation_target_type")
        return tuple(dict.fromkeys(errors))

    def validate(self, record_id: str, *, scope: AccessScope, purpose: ResourceUse = ResourceUse.REFERENCE) -> KnowledgeCandidate:
        self._guard()
        if not isinstance(purpose, ResourceUse):
            raise ValueError("Declared resource use required.")
        record = self._require(record_id, scope)
        if record.state not in (CandidateState.STAGED, CandidateState.VALIDATED):
            raise ValueError("Only staged or validated candidates can be validated.")
        generation = self._generation
        errors = self._errors(record, purpose)
        self._guard()
        if self._generation != generation or self._records.get(record_id) != record:
            raise ValueError("Candidate changed during resource validation.")
        record = replace(record, state=CandidateState.STAGED if errors else CandidateState.VALIDATED, validation_errors=errors, validation_purpose=purpose if not errors else None)
        self._records[record_id] = record
        self._generation += 1
        return record

    def review(self, record_id: str, *, scope: AccessScope, reviewer_id: str, accept: bool, reason: str) -> KnowledgeCandidate:
        self._guard()
        text(reviewer_id, "Reviewer")
        text(reason, "Review reason")
        record = self._require(record_id, scope)
        if type(accept) is not bool or record.state is not CandidateState.VALIDATED or reviewer_id == record.proposed_by:
            raise ValueError("Review needs a validated candidate and an independent reviewer.")
        generation = self._generation
        errors = self._errors(record, record.validation_purpose)
        self._guard()
        if self._generation != generation or self._records.get(record_id) != record:
            raise ValueError("Candidate or source state changed during review.")
        if accept and errors:
            raise ValueError("Dependencies or sources changed since validation.")
        record = replace(record, state=CandidateState.REVIEWED if accept else CandidateState.REJECTED, reviewed_by=reviewer_id, review_reason=reason)
        self._records[record_id] = record
        self._generation += 1
        return record

    def revoke(self, record_id: str, *, scope: AccessScope, reason: str) -> tuple[str, ...]:
        self._guard()
        text(reason, "Revocation reason")
        self._require(record_id, scope)
        affected = {record_id}
        while True:
            more = {r.record_id for r in self._records.values() if r.scope == scope and affected.intersection(r.dependencies)}
            if more <= affected:
                break
            affected |= more
        for identifier in affected:
            self._records[identifier] = replace(self._records[identifier], state=CandidateState.REVOKED, review_reason=reason)
        self._generation += 1
        return tuple(sorted(affected))

    def revoke_source(self, source_id: str, version: str, *, reason: str) -> tuple[str, ...]:
        self._guard()
        text(reason, "Revocation reason")
        key = (source_id, version)
        if key not in self._sources:
            raise KeyError("Unknown source version.")
        self._revoked_sources.add(key)
        self._revoked_fingerprints.add(self._source_fingerprint(key))
        self._generation += 1
        affected: set[str] = set()
        for r in tuple(self._records.values()):
            if any(s.key == key for s in r.sources):
                affected.update(self.revoke(r.record_id, scope=r.scope, reason=reason))
        return tuple(sorted(affected))

    def export_state(self, *, scope: AccessScope) -> dict:
        self._guard()
        if not isinstance(scope, AccessScope):
            raise ValueError("Typed checkpoint scope required.")
        records = self.query(scope=scope)
        keys = {source.key for record in records for source in record.sources}
        # Preserve even source-only revocations across restart without disclosing
        # another scope's source identifiers or source metadata in this export.
        return envelope('knowledge', scope, {'records': records, 'sources': tuple(self._sources[k] for k in sorted(keys) if k in self._sources), 'revoked_sources': tuple(sorted(keys & self._revoked_sources)), 'revoked_fingerprints': tuple(sorted(self._revoked_fingerprints))})

    def restore_state(self, state: Mapping[str, object], *, scope: AccessScope, expected_checksum: str) -> None:
        self._guard()
        generation = self._generation
        types = {c.__name__: c for c in (AccessScope, SourceStamp, ResourceUse, KnowledgeClaim, Concept, SemanticRelation, RelationKind, Lexeme, Sense, CandidateState, KnowledgeCandidate)}
        payload = unpack(state, 'knowledge', scope, expected_checksum, types)
        if set(payload) != {'records', 'sources', 'revoked_sources', 'revoked_fingerprints'} or any(not isinstance(v, tuple) for v in payload.values()):
            raise ValueError('Invalid knowledge checkpoint payload.')
        records, sources, revoked = (payload[k] for k in ('records', 'sources', 'revoked_sources'))
        fingerprints = payload['revoked_fingerprints']
        if any(not isinstance(f, str) or len(f) != 64 or any(c not in '0123456789abcdef' for c in f) for f in fingerprints):
            raise ValueError('Invalid revoked source fingerprint.')
        if any(not isinstance(r, KnowledgeCandidate) or r.scope != scope for r in records) or any(not isinstance(s, SourceStamp) for s in sources):
            raise ValueError('Knowledge checkpoint scope/type mismatch.')
        if len({r.record_id for r in records}) != len(records) or len({s.key for s in sources}) != len(sources):
            raise ValueError('Duplicate checkpoint identifiers.')
        if any(not isinstance(k, tuple) or len(k) != 2 or any(not isinstance(i, str) or not i.strip() for i in k) for k in revoked):
            raise ValueError('Invalid source revocation key.')
        incoming = {r.record_id: r for r in records}
        source_map = {s.key: s for s in sources}
        for r in records:
            old = self._records.get(r.record_id)
            if old is not None and old.scope != scope:
                raise ValueError('Cross-scope knowledge collision.')
            if old is not None and old.state is CandidateState.REVOKED and r.state is not CandidateState.REVOKED:
                raise ValueError('Cannot reactivate revoked knowledge.')
            if r.state in (CandidateState.VALIDATED, CandidateState.REVIEWED, CandidateState.REJECTED) and (r.validation_errors or not isinstance(r.validation_purpose, ResourceUse)):
                raise ValueError('Invalid validated knowledge state.')
            if r.state in (CandidateState.REVIEWED, CandidateState.REJECTED) and (not r.reviewed_by or r.reviewed_by == r.proposed_by or not r.review_reason):
                raise ValueError('Missing independent knowledge review.')
            required = ()
            if isinstance(r.payload, Sense):
                required = (r.payload.lexeme_record, r.payload.concept_record)
            elif isinstance(r.payload, SemanticRelation):
                required = (r.payload.source_record, r.payload.target_record)
            if not set(required) <= set(r.dependencies):
                raise ValueError('Payload dependencies missing from checkpoint.')
        for key, source in source_map.items():
            if key in self._sources and self._sources[key] != source:
                raise ValueError('Source version collision.')
        assert_acyclic({r.record_id: r.dependencies for r in records})
        trial = KnowledgeRegistry(self._guard, self._policy)
        trial._records = incoming
        trial._sources = source_map
        trial._revoked_sources = set(revoked) | self._revoked_sources
        trial._revoked_fingerprints = set(fingerprints) | self._revoked_fingerprints
        if not set(revoked) <= set(source_map):
            raise ValueError('Revocation references missing source.')
        for r in records:
            if r.state in (CandidateState.VALIDATED, CandidateState.REVIEWED, CandidateState.REJECTED) and trial._errors(r, r.validation_purpose):
                raise ValueError('Checkpoint contains invalid reviewed dependencies or sources.')
        # All checks completed before swapping scope state.
        self._guard()
        if self._generation != generation:
            raise ValueError('Knowledge state changed during checkpoint validation.')
        self._records = {**{i: r for i, r in self._records.items() if r.scope != scope}, **incoming}
        self._sources.update(source_map)
        self._revoked_sources.update(revoked)
        self._revoked_fingerprints.update(fingerprints)
        self._generation += 1

    def checkpoint(self, port: StoragePort, key: str, *, scope: AccessScope) -> str:
        text(key, 'Storage key')
        state = self.export_state(scope=scope)
        port.save(key, state)
        return state['sha256']

    def restore_checkpoint(self, port: StoragePort, key: str, *, scope: AccessScope, expected_checksum: str) -> None:
        self._guard()
        text(key, 'Storage key')
        self.restore_state(port.load(key), scope=scope, expected_checksum=expected_checksum)

    @property
    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType({"candidate_count": len(self._records), "source_count": len(self._sources), "reviewed_count": sum(r.state is CandidateState.REVIEWED for r in self._records.values()), "canonical_write_enabled": False, "source_content_retained": False})


@dataclass(frozen=True, slots=True)
class CurriculumBlock:
    block_id: str
    title: str | None = None
    loaded: bool = False


class CurriculumCatalog:
    """Structural 00..18 slots. No content or competency is implied by a slot."""
    def __init__(self, require_ready: Callable[[], None]) -> None:
        self._guard = require_ready

    @property
    def blocks(self) -> tuple[CurriculumBlock, ...]:
        self._guard()
        import json
        from pathlib import Path
        metadata = json.loads(Path(__file__).with_name('curriculum_structure.json').read_text(encoding='utf-8'))
        if metadata['schema_version'] != 1 or metadata['content_loaded'] is not False:
            raise ValueError('Invalid structural curriculum manifest.')
        blocks = tuple(CurriculumBlock(row['block_id'], row['title']) for row in metadata['blocks'])
        if tuple(b.block_id for b in blocks) != tuple(f'{n:02d}' for n in range(19)):
            raise ValueError('Curriculum manifest must declare 00..18 exactly once.')
        return blocks

    @property
    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType({"structural_block_count": 19, "loaded_block_count": 0, "competency_claimed": False})
