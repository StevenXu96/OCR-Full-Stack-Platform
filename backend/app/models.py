from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime

class Run(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    filename: str
    filepath: str
    status: str = "PENDING"  # PENDING, RUNNING, COMPLETED, FAILED
    created_at: datetime = Field(default_factory=datetime.utcnow)
    finished_at: Optional[datetime] = None
    ocr_text: Optional[str] = None
    error: Optional[str] = None
