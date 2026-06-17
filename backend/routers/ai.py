from fastapi import APIRouter

router = APIRouter()

@router.post("/ai/summarize")
def summarize():
    return {
        "summary": "AI summary will appear here"
    }

@router.post("/ai/generate-quiz")
def generate_quiz():
    return {
        "quiz": [
            "Question 1",
            "Question 2",
            "Question 3"
        ]
    }