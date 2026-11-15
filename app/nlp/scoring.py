from functools import lru_cache

import numpy as np
from nltk import word_tokenize
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer


@lru_cache(maxsize=1)
def stop_words() -> frozenset:
    return frozenset(stopwords.words("english"))


def content_words(text: str) -> list[str]:
    stop = stop_words()
    return [w.lower() for w in word_tokenize(text)
            if w.isalpha() and w.lower() not in stop and len(w) > 2]


def tfidf_scores(sentences: list[str], top_keywords: int = 12):
    """Har sentence ko ek 'document' maanke TF-IDF nikalta hai.
    Return: (har sentence ka score, document keywords)"""
    if not sentences:
        return [], []

    vec = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), sublinear_tf=True)
    try:
        matrix = vec.fit_transform(sentences)
    except ValueError:                          # saare words stopwords the
        return [0.0] * len(sentences), []

    sums = np.asarray(matrix.sum(axis=1)).ravel()
    n_terms = np.maximum(np.asarray((matrix > 0).sum(axis=1)).ravel(), 1)
    scores = sums / np.sqrt(n_terms)            # lambe sentences ko unfair advantage na mile

    for i in range(min(2, len(scores))):        # shuru ke sentences ko thoda bonus
        scores[i] *= 1.15

    totals = np.asarray(matrix.sum(axis=0)).ravel()
    terms = vec.get_feature_names_out()
    keywords = [str(terms[i]) for i in totals.argsort()[::-1][:top_keywords]]
    return scores.tolist(), keywords


def select_top_sentences(sentences: list[str], scores: list[float], k: int) -> list[str]:
    candidates = [i for i, s in enumerate(sentences) if len(s.split()) >= 5]
    if not candidates:
        candidates = list(range(len(sentences)))
    ranked = sorted(candidates, key=lambda i: scores[i], reverse=True)[:k]
    ranked.sort()                               # original order maintain karo
    return [sentences[i] for i in ranked]