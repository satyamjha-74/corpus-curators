from dataclasses import dataclass, field


@dataclass
class Context:
    text: str
    paragraphs: list[str]
    sentences: list[str]
    chunks: list[str]
    scores: list[float]                  # har sentence ka TF-IDF score
    keywords: list[str]
    key_sentences: list[str] = field(default_factory=list)