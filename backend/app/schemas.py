from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class RunCreate(BaseModel):
    filename: str

class RunRead(BaseModel):
    id: int
    filename: str
    status: str
    created_at: datetime
    finished_at: Optional[datetime]
    ocr_text: Optional[str]
    error: Optional[str]

    class Config:
        orm_mode = True
