from app.analyzers.base import get_analyzers   # package import se saare analyzers autoload hote hain
from app.core.config import settings
from app.core.context import Context
from app.nlp.scoring import select_top_sentences, tfidf_scores
from app.nlp.text import make_chunks, split_paragraphs, split_sentences
from app.summarizers import get_llm


def build_context(text: str) -> Context:
    sentences = split_sentences(text)
    if not sentences:
        raise ValueError("Document khaali hai.")
    scores, keywords = tfidf_scores(sentences)
    return Context(
        text=text,
        paragraphs=split_paragraphs(text),
        sentences=sentences,
        chunks=make_chunks(sentences, settings.CHUNK_MAX_WORDS),
        scores=scores,
        keywords=keywords,
    )


def make_summary(ctx: Context, use_llm: bool):
    extractive = " ".join(ctx.key_sentences)
    if use_llm:
        provider = get_llm()
        if provider:
            out = provider.summarize(extractive)
            if out:
                return out, provider.label
    return extractive, "Extractive (bina LLM)"


def run_analyzers(ctx: Context) -> list[dict]:
    results = []
    for a in get_analyzers():
        try:
            data = a.run(ctx)
        except Exception as e:               # ek analyzer fail ho to baaki chalte rahein
            print(f"Analyzer '{a.name}' fail hua:", e)
            continue
        results.append({
            "name": a.name, "title": a.title, "subtitle": a.subtitle,
            "display": a.display, "wide": a.wide, "data": data,
        })
    return results


def run_pipeline(text: str, use_llm: bool = True, length: str = "medium") -> dict:
    ctx = build_context(text)

    k = settings.LENGTHS.get(length, settings.LENGTHS["medium"])
    k = min(k, len(ctx.sentences))
    ctx.key_sentences = select_top_sentences(ctx.sentences, ctx.scores, k)

    summary, method = make_summary(ctx, use_llm)

    return {
        "summary": summary,
        "method": method,
        "stats": [
            {"label": "Words", "value": len(text.split())},
            {"label": "Paragraphs", "value": len(ctx.paragraphs)},
            {"label": "Sentences", "value": len(ctx.sentences)},
            {"label": "Chunks", "value": len(ctx.chunks)},
            {"label": "Summary words", "value": len(summary.split())},
        ],
        "analyses": run_analyzers(ctx),
        "key_sentences": ctx.key_sentences,
    }