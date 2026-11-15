from fastapi import APIRouter, File, Form, UploadFile
from fastapi.responses import JSONResponse
from starlette.concurrency import run_in_threadpool

from app.analyzers.base import get_analyzers
from app.core.config import settings
from app.nlp.text import clean_text
from app.readers import read_upload, supported_extensions
from app.services.pipeline import run_pipeline

router = APIRouter()


def fail(message: str, code: int = 400):
    return JSONResponse({"error": message}, status_code=code)


@router.get("/features")
def features():
    """Debugging ke liye: kaun kaun se features ON hain."""
    return {
        "analyzers": [{"name": a.name, "title": a.title} for a in get_analyzers()],
        "file_types": supported_extensions(),
        "lengths": list(settings.LENGTHS),
    }


@router.post("/summarize")
async def summarize(
    file: UploadFile | None = File(None),
    text: str = Form(""),
    use_llm: bool = Form(True),
    length: str = Form("medium"),
):
    try:
        if file and file.filename:
            raw = await file.read()
            if not raw:
                return fail("File khaali hai.")
            if len(raw) > settings.MAX_FILE_MB * 1024 * 1024:
                return fail(f"File {settings.MAX_FILE_MB} MB se badi hai.")
            content = clean_text(read_upload(raw, file.filename))
        elif text.strip():
            content = clean_text(text)
        else:
            return fail("Pehle file upload karo ya text paste karo.")

        if len(content.split()) < settings.MIN_WORDS:
            return fail(f"Text bahut chhota hai (kam se kam {settings.MIN_WORDS} words chahiye).")

        # NLP kaam heavy hai, isliye threadpool me chalate hain taaki server block na ho
        return await run_in_threadpool(run_pipeline, content, use_llm, length)

    except ValueError as e:
        return fail(str(e))
    except Exception as e:
        print("Unexpected error:", e)
        return fail("Kuch galat ho gaya. Dusri file try karo.", 500)