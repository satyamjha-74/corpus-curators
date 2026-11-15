from app.analyzers.base import Analyzer, register


@register
class Keywords(Analyzer):
    name = "keywords"
    title = "Keywords"
    subtitle = "(TF-IDF)"
    display = "tags"
    order = 10

    def run(self, ctx):
        return [{"text": k} for k in ctx.keywords]