from typing import Optional
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    session_id: str = Field(..., min_length=1, max_length=50)
    message: str = Field(..., min_length=1, max_length=200)


class ChatResponse(BaseModel):
    reply: str
    history: list[str]


class StudentIn(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    dept: str = Field(default="CSE", min_length=2, max_length=20)
    marks: int = Field(..., ge=0, le=100)
    remarks: Optional[str] = None