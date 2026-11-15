import io

from app.readers import reader


@reader(".pdf")
def read_pdf(raw: bytes) -> str:
    from pypdf import PdfReader

    pages = [(p.extract_text() or "") for p in PdfReader(io.BytesIO(raw)).pages]
    text = "\n\n".join(pages).strip()
    if not text:
        raise ValueError("PDF se text nahi mila. Shayad ye scanned PDF hai.")
    return text