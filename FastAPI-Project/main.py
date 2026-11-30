import os
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import students, chat

# Load environment variables
load_dotenv()

APP_NAME = os.getenv("APP_NAME", "Student and Chat API")
DEBUG = os.getenv("DEBUG", "false").lower() == "true"

CORS_ORIGINS = os.getenv(
    "CORS_ORIGINS",
    "http://localhost:5500"
).split(",")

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


app.include_router(students.router)
app.include_router(chat.router)