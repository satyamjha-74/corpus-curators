from pathlib import Path

import pytest

from app.core.nlp_setup import ensure_nltk_data

ensure_nltk_data()

from app.analyzers.base import Analyzer, get_analyzers, register  # noqa: E402
from app.nlp.text import clean_text, split_sentences, make_chunks  # noqa: E402
from app.readers import read_upload, supported_extensions         # noqa: E402
from app.services.pipeline import run_pipeline                    # noqa: E402

SAMPLE = (Path(__file__).parent.parent / "samples" / "sample_medical.txt").read_text(encoding="utf-8")


def test_clean_text():
    assert clean_text("a   b\n\n\n\nc") == "a b\n\nc"


def test_sentence_split():
    s = split_sentences("This is one. This is two. This is three.")
    assert len(s) == 3


def test_chunks_respect_limit():
    sents = ["word " * 100] * 5
    chunks = make_chunks([x.strip() for x in sents], max_words=250)
    assert len(chunks) >= 2


def test_pipeline_without_llm():
    r = run_pipeline(SAMPLE, use_llm=False)
    assert r["summary"]
    assert r["analyses"]
    assert r["method"].startswith("Extractive")


def test_summary_shorter_than_original():
    r = run_pipeline(SAMPLE, use_llm=False, length="short")
    assert len(r["summary"]) < len(SAMPLE)


def test_default_analyzers_registered():
    names = {a.name for a in get_analyzers()}
    assert {"keywords", "bigrams", "trigrams", "noun_phrases", "cfd"} <= names


def test_custom_analyzer_gets_picked_up():
    @register
    class Dummy(Analyzer):
        name = "dummy_test"
        title = "Dummy"

        def run(self, ctx):
            return [{"text": "ok"}]

    r = run_pipeline(SAMPLE, use_llm=False)
    assert any(a["name"] == "dummy_test" for a in r["analyses"])


def test_supported_files():
    assert {".txt", ".pdf"} <= set(supported_extensions())


def test_txt_reader():
    assert read_upload(b"hello world", "a.txt") == "hello world"


def test_unsupported_file():
    with pytest.raises(ValueError):
        read_upload(b"abc", "file.xyz")