import requests

from app.core.config import settings
from app.summarizers.base import Summarizer

PROMPT = (
    "You are a careful assistant. Summarize the following extracted sentences "
    "from a medical or legal document in 4-6 short bullet points. "
    "Use only the given text. Do not add new facts. If something is unclear, "
    "do not guess.\n\n"
)


class GeminiSummarizer(Summarizer):
    name = "gemini"
    label = "LLM (Gemini)"

    def available(self) -> bool:
        return bool(settings.GEMINI_API_KEY)

    def summarize(self, text: str) -> str | None:
        url = ("https://generativelanguage.googleapis.com/v1beta/models/"
               f"{settings.GEMINI_MODEL}:generateContent")
        try:
            r = requests.post(
                url,
                headers={"x-goog-api-key": settings.GEMINI_API_KEY,
                         "Content-Type": "application/json"},
                json={"contents": [{"parts": [{"text": PROMPT + text}]}]},
                timeout=40,
            )
            r.raise_for_status()
            return r.json()["candidates"][0]["content"]["parts"][0]["text"].strip()
        except Exception as e:
            print("LLM error:", e)
            return None