import re

import spacy

# Blank spaCy model + sentencizer: koi extra model download nahi chahiye
_nlp = spacy.blank("en")
_nlp.add_pipe("sentencizer")
_nlp.max_length = 2_000_000


def clean_text(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"[ \t]+", " ", text)        # extra spaces
    text = re.sub(r"\n{3,}", "\n\n", text)     # repeated blank lines
    return text.strip()


def split_paragraphs(text: str) -> list[str]:
    return [p.strip() for p in text.split("\n\n") if p.strip()]


def split_sentences(text: str) -> list[str]:
    out = []
    for s in _nlp(text).sents:
        s = " ".join(s.text.split())
        if s:
            out.append(s)
    return out


def make_chunks(sentences: list[str], max_words: int = 250) -> list[str]:
    """Sentences ko jodkar chhote sections (chunks) banata hai."""
    chunks, current, count = [], [], 0
    for s in sentences:
        n = len(s.split())
        if current and count + n > max_words:
            chunks.append(" ".join(current))
            current, count = [], 0
        current.append(s)
        count += n
    if current:
        chunks.append(" ".join(current))
    return chunks