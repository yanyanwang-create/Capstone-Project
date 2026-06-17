import os
from fastapi import APIRouter
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()

router = APIRouter()
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))


@router.post("/ai/summarize")
def summarize():
    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=300,
        messages=[
            {
                "role": "user",
                "content": "Summarize this study note in simple student-friendly English: FastAPI is used to build backend APIs. SQLAlchemy connects Python code to the database. Alembic manages database migrations."
            }
        ],
    )
    return {"summary": message.content[0].text}


@router.post("/ai/generate-quiz")
def generate_quiz():
    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=400,
        messages=[
            {
                "role": "user",
                "content": "Create 3 short quiz questions based on this note: FastAPI creates API endpoints. SQLAlchemy defines database models. Alembic tracks database changes."
            }
        ],
    )
    return {"quiz": message.content[0].text}