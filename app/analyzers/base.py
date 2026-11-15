from app.core.config import settings
from app.core.context import Context

_REGISTRY: dict = {}


class Analyzer:
    """Har naya NLP feature is class ko inherit karega.

    display options (frontend inhe samajhta hai):
      "tags" -> [{"text": "...", "count": 3}]      (count optional)
      "list" -> ["line 1", "line 2"]
      "rows" -> [{"label": "...", "value": "..."}]
    """
    name: str = ""          # unique id, jaise "keywords"
    title: str = ""         # card ka heading
    subtitle: str = ""      # chhota grey text
    display: str = "tags"
    wide: bool = False      # True = poori width ka card
    order: int = 100        # chhota number = pehle dikhega

    def run(self, ctx: Context):
        raise NotImplementedError


def register(cls):
    """Decorator: class ko registry me daalta hai."""
    inst = cls()
    if not inst.name:
        raise ValueError(f"{cls.__name__} ka name khaali hai")
    _REGISTRY[inst.name] = inst
    return cls


def get_analyzers() -> list[Analyzer]:
    items = list(_REGISTRY.values())
    if settings.ENABLED_ANALYZERS:
        items = [a for a in items if a.name in settings.ENABLED_ANALYZERS]
    return sorted(items, key=lambda a: a.order)