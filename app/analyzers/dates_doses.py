import re
from collections import Counter

from app.analyzers.base import Analyzer, register

PATTERN = re.compile(
    r"\b(?:\d{1,2}[/-]\d{1,2}[/-]\d{2,4}"
    r"|\d+(?:\.\d+)?\s?(?:mg|ml|mcg|kg|%|days?|weeks?|months?|years?)"
    r")\b",
    re.IGNORECASE,
)


@register
class DatesAndDoses(Analyzer):
    name = "dates_doses"
    title = "Dates, doses and durations"
    order = 25

    def run(self, ctx):
        found = Counter(m.group(0).lower() for m in PATTERN.finditer(ctx.text))
        return [{"text": t, "count": c} for t, c in found.most_common(15)]