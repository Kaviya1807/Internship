from fastapi import APIRouter, HTTPException, Depends
from schemas import ChatRequest, ChatResponse
import os
from pathlib import Path
from dotenv import load_dotenv

ENV_FILE = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(ENV_FILE)

BOT_NAME = os.getenv("BOT_NAME", "KaviyaBot")

router = APIRouter()

sessions = {}


# Dependency function
def get_sessions():
    return sessions


@router.post("/chat", response_model=ChatResponse)
def chat(
    request: ChatRequest,
    store: dict = Depends(get_sessions)
):
    message = request.message.lower().strip()

    if "hello" in message:
        reply = "Hello! How are you?"
    elif "hi" in message:
        reply = "Hi! Welcome!"
    elif "python" in message:
        reply = "Python is a programming language."
    elif "bye" in message:
        reply = "Goodbye!"
    else:
        reply = "Sorry, I don't understand."

    if request.session_id not in store:
        store[request.session_id] = []

    history = store[request.session_id]

    history.append("You: " + request.message)
    history.append(f"{BOT_NAME}: {reply}")

    return {
        "reply": reply,
        "history": history
    }


@router.get("/history/{session_id}")
def get_history(
    session_id: str,
    store: dict = Depends(get_sessions)
):
    if session_id not in store:
        raise HTTPException(
            status_code=404,
            detail="Session not found"
        )

    return {"history": store[session_id]}


@router.delete("/history/{session_id}")
def delete_history(
    session_id: str,
    store: dict = Depends(get_sessions)
):
    if session_id not in store:
        raise HTTPException(
            status_code=404,
            detail="Session not found"
        )

    del store[session_id]

    return {
        "message": "Chat history deleted successfully"
    }