import os

from dotenv import load_dotenv

load_dotenv()


class Settings:
    # LLM
    LLM_PROVIDER = os.getenv("LLM_PROVIDER", "gemini")
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
    GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")

    # Limits
    MAX_FILE_MB = int(os.getenv("MAX_FILE_MB", "2"))
    MIN_WORDS = 20
    CHUNK_MAX_WORDS = 250

    # Summary length option: naam -> kitne important sentences
    LENGTHS = {"short": 4, "medium": 7, "detailed": 12}

    # Khaali = saare analyzers ON.
    # Kuch hi chalane ho to: ENABLED_ANALYZERS=keywords,bigrams
    ENABLED_ANALYZERS = [
        x.strip() for x in os.getenv("ENABLED_ANALYZERS", "").split(",") if x.strip()
    ]


settings = Settings()