from nltk import ConditionalFreqDist

from app.analyzers.base import Analyzer, register
from app.nlp.scoring import content_words


@register
class SectionCFD(Analyzer):
    name = "cfd"
    title = "Section-wise top words"
    subtitle = "(Conditional Frequency Distribution)"
    display = "rows"
    wide = True
    order = 50

    def run(self, ctx):
        # condition = section number, event = word
        cfd = ConditionalFreqDist(
            (i + 1, w) for i, ch in enumerate(ctx.chunks) for w in content_words(ch)
        )
        return [
            {"label": f"Section {c}",
             "value": ", ".join(w for w, _ in cfd[c].most_common(5))}
            for c in cfd.conditions()
        ]