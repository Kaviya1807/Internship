
import os
from dotenv import load_dotenv

from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from routers import students, chat
from database import Base, engine, get_db
from models import Note
from schemas import NoteCreate, NoteResponse

# Load environment variables
load_dotenv()

APP_NAME = os.getenv("APP_NAME", "Student and Chat API")
DEBUG = os.getenv("DEBUG", "false").lower() == "true"

CORS_ORIGINS = os.getenv(
    "CORS_ORIGINS",
    "http://localhost:5500"
).split(",")

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=APP_NAME,
    debug=DEBUG
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Existing Day 5 routes
@app.get("/")
def home():
    return {"message": "Hello World"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/async-demo")
async def async_demo():
    return {
        "message": "Async function is working!"
    }


# Existing routers
app.include_router(students.router)
app.include_router(chat.router)


# DAY 6 - NOTES CRUD API

# POST - Create note
@app.post("/notes/", response_model=NoteResponse)
def create_note(note: NoteCreate, db: Session = Depends(get_db)):

    new_note = Note(
        title=note.title,
        content=note.content
    )

    db.add(new_note)
    db.commit()
    db.refresh(new_note)

    return new_note


# GET - Get all notes
@app.get("/notes/", response_model=list[NoteResponse])
def get_notes(db: Session = Depends(get_db)):

    return db.query(Note).all()


# GET - Get note by ID
@app.get("/notes/{note_id}", response_model=NoteResponse)
def get_note(note_id: int, db: Session = Depends(get_db)):

    note = db.query(Note).filter(Note.id == note_id).first()

    if note is None:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    return note


# PUT - Update note
@app.put("/notes/{note_id}", response_model=NoteResponse)
def update_note(
    note_id: int,
    updated_note: NoteCreate,
    db: Session = Depends(get_db)
):

    note = db.query(Note).filter(Note.id == note_id).first()

    if note is None:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    note.title = updated_note.title
    note.content = updated_note.content

    db.commit()
    db.refresh(note)

    return note


# DELETE - Delete note
@app.delete("/notes/{note_id}")
def delete_note(note_id: int, db: Session = Depends(get_db)):

    note = db.query(Note).filter(Note.id == note_id).first()

    if note is None:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    db.delete(note)
    db.commit()

    return {
        "message": "Note deleted successfully"
    }
