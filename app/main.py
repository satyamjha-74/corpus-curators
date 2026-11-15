from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.core.config import settings
from app.core.nlp_setup import ensure_nltk_data

ensure_nltk_data()   # routes import hone se pehle NLTK data ready hona chahiye

from app.api.routes import router as api_router   # noqa: E402
from app.readers import supported_extensions      # noqa: E402

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(title="Team Corpus Curators - DocBrief")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
app.include_router(api_router, prefix="/api")
templates = Jinja2Templates(directory=BASE_DIR / "templates")


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    exts = supported_extensions()
    return templates.TemplateResponse(request, "index.html", {
        "max_mb": settings.MAX_FILE_MB,
        "accept": ",".join(exts),
        "types_text": " / ".join(exts),
    })


@app.get("/health")
def health():
    return {"status": "ok"}