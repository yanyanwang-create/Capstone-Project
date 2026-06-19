from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine
from models.note import Note
from models.quiz import Quiz
from routers.notes import router as notes_router
from routers.quizzes import router as quizzes_router
from routers.ai import router as ai_router

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(notes_router)
app.include_router(quizzes_router)
app.include_router(ai_router)

Note.metadata.create_all(bind=engine)
Quiz.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {"message": "Capstone Project API is running!"}