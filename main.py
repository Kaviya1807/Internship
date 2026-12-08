import joblib
from pydantic import BaseModel
import logging

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from models import Note, Message
from schemas import NoteCreate, NoteResponse, MessageCreate, MessageResponse
# Logging setup
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

# Create database tables
Base.metadata.create_all(bind=engine)

# FastAPI application
app = FastAPI(title="Day 6 Notes API")


@app.get("/")
def home():
    return {"message": "Notes API is working"}


@app.post("/notes/", response_model=NoteResponse)
def create_note(note: NoteCreate, db: Session = Depends(get_db)):
    new_note = Note(
        title=note.title,
        content=note.content
    )

    db.add(new_note)
    db.commit()
    db.refresh(new_note)

    logger.info("New note created: ID %s", new_note.id)

    return new_note


@app.get("/notes/", response_model=list[NoteResponse])
def get_notes(db: Session = Depends(get_db)):
    return db.query(Note).all()


@app.get("/notes/{note_id}", response_model=NoteResponse)
def get_note(note_id: int, db: Session = Depends(get_db)):
    note = db.query(Note).filter(Note.id == note_id).first()

    if note is None:
        raise HTTPException(status_code=404, detail="Note not found")

    return note


@app.put("/notes/{note_id}", response_model=NoteResponse)
def update_note(
    note_id: int,
    updated_note: NoteCreate,
    db: Session = Depends(get_db)
):
    note = db.query(Note).filter(Note.id == note_id).first()

    if note is None:
        raise HTTPException(status_code=404, detail="Note not found")

    note.title = updated_note.title
    note.content = updated_note.content

    db.commit()
    db.refresh(note)

    logger.info("Note updated: ID %s", note_id)

    return note


@app.delete("/notes/{note_id}")
def delete_note(note_id: int, db: Session = Depends(get_db)):
    note = db.query(Note).filter(Note.id == note_id).first()

    if note is None:
        raise HTTPException(status_code=404, detail="Note not found")

    db.delete(note)
    db.commit()

    logger.info("Note deleted: ID %s", note_id)

    return {"message": "Note deleted successfully"}

@app.post("/messages/", response_model=MessageResponse)
def create_message(
    message: MessageCreate,
    db: Session = Depends(get_db)
):
    new_message = Message(
        user_message=message.user_message,
        bot_response=message.bot_response
    )

    db.add(new_message)
    db.commit()
    db.refresh(new_message)

    logger.info("New message saved: ID %s", new_message.id)

    return new_message


@app.get("/messages/", response_model=list[MessageResponse])
def get_messages(db: Session = Depends(get_db)):
    return db.query(Message).all()
# Load trained NLP model
spam_model = joblib.load("spam_model.joblib")
tfidf_vectorizer = joblib.load("tfidf_vectorizer.joblib")


# Request schema
class TextRequest(BaseModel):
    text: str


# Text classification API
@app.post("/classify-text")
def classify_text(request: TextRequest):

    cleaned_text = request.text.lower()

    text_vector = tfidf_vectorizer.transform([cleaned_text])

    prediction = spam_model.predict(text_vector)[0]

    return {
        "message": request.text,
        "prediction": prediction
    }
