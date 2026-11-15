FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    NLTK_DATA=/usr/share/nltk_data

WORKDIR /code

# Pehle requirements, taaki Docker cache kaam kare
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# NLTK data image ke andar hi download
RUN python -m nltk.downloader -d /usr/share/nltk_data \
    punkt_tab averaged_perceptron_tagger_eng stopwords

COPY app ./app

EXPOSE 8000

# Render PORT variable deta hai, local pe 8000 chalega
CMD ["sh", "-c", "uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}"]