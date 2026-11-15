from collections import Counter

from nltk import ngrams, word_tokenize

from app.analyzers.base import Analyzer, register
from app.nlp.scoring import stop_words


def top_ngrams(sentences, n, top=10):
    stop = stop_words()
    counter = Counter()
    for s in sentences:
        toks = [w.lower() for w in word_tokenize(s) if w.isalpha()]
        for g in ngrams(toks, n):
            if g[0] in stop or g[-1] in stop:          # "of the patient" jaise bekaar grams skip
                continue
            counter[" ".join(g)] += 1
    return [{"text": g, "count": c} for g, c in counter.most_common(top) if c >= 2]


@register
class Bigrams(Analyzer):
    name = "bigrams"
    title = "Common 2-word phrases"
    subtitle = "(Bigrams)"
    order = 30

    def run(self, ctx):
        return top_ngrams(ctx.sentences, 2)


@register
class Trigrams(Analyzer):
    name = "trigrams"
    title = "Common 3-word phrases"
    subtitle = "(Trigrams)"
    order = 40

    def run(self, ctx):
        return top_ngrams(ctx.sentences, 3)