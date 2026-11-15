from collections import Counter

from nltk import RegexpParser, pos_tag, word_tokenize

from app.analyzers.base import Analyzer, register

# CHUNKING: { } = sab kuch ek group me daalo.
# CHINKING: } { = jo tags useful nahi hain (verbs, prepositions, etc.) unhe nikaal do.
# Har chink rule alag line me hai, ye NLTK ke naye version me bhi chalta hai.
_GRAMMAR = r"""
NP:
  {<.*>+}
  }<VB.*>{
  }<IN>{
  }<DT>{
  }<CC>{
  }<TO>{
  }<MD>{
  }<RB.*>{
  }<PRP.*>{
  }<WDT>{
  }<WP>{
"""
_parser = RegexpParser(_GRAMMAR)


def _phrases_from_leaves(leaves):
    """Punctuation (comma, full stop, etc.) pe phrase todta hai."""
    current = []
    for word, _tag in leaves:
        if word.isalpha():
            current.append(word.lower())
        else:
            if current:
                yield current
            current = []
    if current:
        yield current


@register
class NounPhrases(Analyzer):
    name = "noun_phrases"
    title = "Noun phrases"
    subtitle = "(Chunking + Chinking)"
    order = 20

    def run(self, ctx):
        counter = Counter()
        for sent in ctx.sentences[:400]:               # speed ke liye limit
            tree = _parser.parse(pos_tag(word_tokenize(sent)))
            for sub in tree.subtrees(filter=lambda t: t.label() == "NP"):
                for words in _phrases_from_leaves(sub.leaves()):
                    phrase = " ".join(words)
                    if 1 <= len(words) <= 4 and len(phrase) > 3:
                        counter[phrase] += 1
        return [{"text": t, "count": c} for t, c in counter.most_common(12)]