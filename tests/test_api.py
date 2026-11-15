from pathlib import Path

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)
SAMPLE = (Path(__file__).parent.parent / "samples" / "sample_medical.txt").read_text(encoding="utf-8")


def test_health():
    r = client.get("/health")
    assert r.status_code == 200 and r.json()["status"] == "ok"


def test_home_page():
    r = client.get("/")
    assert r.status_code == 200 and "DocBrief" in r.text


def test_features():
    r = client.get("/api/features")
    assert r.status_code == 200
    assert ".txt" in r.json()["file_types"]


def test_summarize_pasted_text():
    r = client.post("/api/summarize",
                    data={"text": SAMPLE, "use_llm": "false", "length": "short"})
    assert r.status_code == 200
    body = r.json()
    assert body["summary"] and body["analyses"] and body["stats"]


def test_summarize_txt_upload():
    r = client.post("/api/summarize",
                    data={"use_llm": "false"},
                    files={"file": ("report.txt", SAMPLE.encode(), "text/plain")})
    assert r.status_code == 200


def test_no_input():
    r = client.post("/api/summarize", data={"use_llm": "false"})
    assert r.status_code == 400


def test_too_short_text():
    r = client.post("/api/summarize", data={"text": "too short", "use_llm": "false"})
    assert r.status_code == 400


def test_unsupported_upload():
    r = client.post("/api/summarize",
                    data={"use_llm": "false"},
                    files={"file": ("a.xyz", b"hello world " * 20, "text/plain")})
    assert r.status_code == 400


def test_empty_file():
    r = client.post("/api/summarize",
                    data={"use_llm": "false"},
                    files={"file": ("a.txt", b"", "text/plain")})
    assert r.status_code == 400