from app.core.config import settings
from app.summarizers.base import Summarizer
from app.summarizers.gemini import GeminiSummarizer

# Naya provider add karna ho to yahan ek line jodo
PROVIDERS = {
    "gemini": GeminiSummarizer,
}


def get_llm() -> Summarizer | None:
    cls = PROVIDERS.get(settings.LLM_PROVIDER)
    if not cls:
        return None
    provider = cls()
    return provider if provider.available() else None