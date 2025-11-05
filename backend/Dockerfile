FROM python:3.10-slim

# Install poppler-utils for pdf2image and tesseract for OCR
RUN apt-get update && apt-get install -y poppler-utils tesseract-ocr libtesseract-dev libleptonica-dev pkg-config \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY ./app /app/app
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

ENV STORAGE_DIR=/app/storage
RUN mkdir -p /app/storage

EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
