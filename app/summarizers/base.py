class Summarizer:
    name = ""
    label = ""            # UI me badge pe ye dikhega

    def available(self) -> bool:
        """False ho (jaise API key nahi) to pipeline extractive fallback use karega."""
        return True

    def summarize(self, text: str) -> str | None:
        raise NotImplementedError