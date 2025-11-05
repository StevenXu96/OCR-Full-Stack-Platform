import os
from fastapi import FastAPI, UploadFile, File, BackgroundTasks, Depends, HTTPException
from sqlmodel import Session, select
from .database import init_db, get_session
from .models import Run
from .schemas import RunRead
from .ocr_worker import run_ocr_and_update
from .utils import save_upload_file, presign_get_key, presign_upload_key
from .database import engine
from fastapi.responses import FileResponse, RedirectResponse

app = FastAPI(title="OCR Platform")

@app.on_event("startup")
def on_startup():
    init_db()

@app.post("/api/v1/runs", response_model=RunRead)
async def create_run(file: UploadFile = File(...), background_tasks: BackgroundTasks = None, session: Session = Depends(get_session)):
    valid_prefixes = ["image", "application/pdf"]
    if not any(file.content_type.startswith(vp) for vp in valid_prefixes):
        raise HTTPException(status_code=400, detail="Only images and PDFs are supported")

    filename, filepath = save_upload_file(file)
    run = Run(filename=filename, filepath=filepath)
    session.add(run)
    session.commit()
    session.refresh(run)

    # enqueue background OCR
    background_tasks.add_task(run_ocr_and_update, session, run)
    return run

@app.get("/api/v1/runs", response_model=list[RunRead])
def list_runs(session: Session = Depends(get_session)):
    runs = session.exec(select(Run).order_by(Run.created_at.desc())).all()
    return runs

@app.get("/api/v1/runs/{run_id}", response_model=RunRead)
def get_run(run_id: int, session: Session = Depends(get_session)):
    run = session.get(Run, run_id)
    if not run:
        raise HTTPException(status_code=404, detail="Run not found")
    return run

@app.get("/api/v1/runs/{run_id}/artifact")
def get_artifact(run_id: int):
    # serve the image file directly for preview; if s3, redirect to presigned URL
    from sqlmodel import Session
    with Session(engine) as session:
        run = session.get(Run, run_id)
        if not run:
            raise HTTPException(status_code=404, detail="Run not found")
        fp = run.filepath
        if isinstance(fp, str) and fp.startswith('s3://'):
            # derive key
            _, rest = fp.split('s3://', 1)
            bucket, key = rest.split('/', 1)
            url = presign_get_key(key)
            if url:
                return RedirectResponse(url)
        # else local file
        return FileResponse(fp, media_type="image/*", filename=run.filename)
