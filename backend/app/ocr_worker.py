import pytesseract
from PIL import Image
from pdf2image import convert_from_path
import os
from sqlmodel import Session
from .models import Run
from datetime import datetime
from .utils import download_s3_to_local

def process_file(filepath: str) -> str:
    ext = os.path.splitext(filepath)[1].lower()
    text = ""
    # If filepath is an s3 uri, download locally first
    if isinstance(filepath, str) and filepath.startswith('s3://'):
        filepath = download_s3_to_local(filepath)
    if ext == ".pdf":
        pages = convert_from_path(filepath)
        for i, page in enumerate(pages):
            page_text = pytesseract.image_to_string(page)
            text += f"\n--- Page {i+1} ---\n" + page_text
    else:
        img = Image.open(filepath)
        text = pytesseract.image_to_string(img)
    return text

def run_ocr_and_update(session: Session, run: Run, storage_root: str = "/app/storage"):
    try:
        run.status = "RUNNING"
        session.add(run)
        session.commit()
        session.refresh(run)

        text = process_file(run.filepath)
        run.ocr_text = text
        run.status = "COMPLETED"
        run.finished_at = datetime.utcnow()
        session.add(run)
        session.commit()
    except Exception as e:
        run.status = "FAILED"
        run.error = str(e)
        run.finished_at = datetime.utcnow()
        session.add(run)
        session.commit()
