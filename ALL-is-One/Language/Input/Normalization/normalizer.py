"""NFC only, with reversible source spans and explicitly lexical-free tokenization."""
from dataclasses import dataclass
import re
import unicodedata
from Language.contracts import StructuredLanguageInput
from Language.Contracts.pipeline import TextSpan

MAX_INPUT_CHARACTERS = 32768


@dataclass(frozen=True, slots=True)
class TokenSpan:
    text: str
    normalized: TextSpan
    raw: TextSpan

    def __post_init__(self) -> None:
        if not isinstance(self.text, str) or not self.text or not isinstance(self.normalized, TextSpan) or not isinstance(self.raw, TextSpan):
            raise ValueError('Token spans require text and typed ranges.')


@dataclass(frozen=True, slots=True)
class NormalizedInput:
    source: StructuredLanguageInput
    text: str
    tokens: tuple[TokenSpan, ...]
    changed: bool

    def __post_init__(self) -> None:
        if not isinstance(self.source, StructuredLanguageInput):
            raise TypeError('Normalization requires an original input envelope.')
        if len(self.source.text) > MAX_INPUT_CHARACTERS or self.text != unicodedata.normalize('NFC', self.source.text):
            raise ValueError('Only bounded NFC normalization is supported.')
        if type(self.changed) is not bool or self.changed != (self.text != self.source.text):
            raise ValueError('Incorrect normalization change flag.')
        tokens = tuple(self.tokens)
        object.__setattr__(self, 'tokens', tokens)
        expected = tuple(re.finditer(r'\w+|[^\w\s]', self.text, re.UNICODE))
        if len(tokens) != len(expected):
            raise ValueError('Token coverage mismatch.')
        for token, match in zip(tokens, expected):
            if not isinstance(token, TokenSpan) or (token.normalized.start, token.normalized.end) != match.span() or token.text != match.group():
                raise ValueError('Invalid normalized token slice.')
            if token.raw.end > len(self.source.text):
                raise ValueError('Raw span outside original text.')
        if tokens != _tokens(self.source.text, self.text):
            raise ValueError('Token raw alignment does not match canonical clusters.')


def normalize(source: StructuredLanguageInput) -> NormalizedInput:
    if not isinstance(source, StructuredLanguageInput):
        raise TypeError('Normalization requires StructuredLanguageInput.')
    raw = source.text
    if len(raw) > MAX_INPUT_CHARACTERS:
        raise ValueError('Language input exceeds character bound.')
    text = unicodedata.normalize('NFC', raw)
    return NormalizedInput(source, text, _tokens(raw, text), text != raw)


def _tokens(raw: str, text: str) -> tuple[TokenSpan, ...]:
    # Whole canonical clusters preserve reorder/composition source coverage.
    mapping: list[tuple[int, int]] = []
    cluster_start = 0
    cluster = raw[0]
    pieces: list[str] = []
    for index, char in enumerate(raw[1:], 1):
        combines = bool(unicodedata.combining(char)) or (
            unicodedata.normalize('NFC', cluster + char)
            != unicodedata.normalize('NFC', cluster) + unicodedata.normalize('NFC', char)
        )
        if combines:
            cluster += char
        else:
            piece = unicodedata.normalize('NFC', cluster)
            pieces.append(piece)
            mapping.extend([(cluster_start, index)] * len(piece))
            cluster_start, cluster = index, char
    piece = unicodedata.normalize('NFC', cluster)
    pieces.append(piece)
    mapping.extend([(cluster_start, len(raw))] * len(piece))
    if ''.join(pieces) != text:
        raise ValueError('NFC mapping boundary unsupported.')
    tokens = []
    for match in re.finditer(r'\w+|[^\w\s]', text, re.UNICODE):
        spans = mapping[match.start():match.end()]
        tokens.append(TokenSpan(match.group(), TextSpan(*match.span()), TextSpan(min(s[0] for s in spans), max(s[1] for s in spans))))
    return tuple(tokens)
