from fastapi import APIRouter

router = APIRouter()

@router.get("/quizzes")
def get_quizzes():
    return {"message": "All quizzes"}

@router.post("/quizzes")
def create_quiz():
    return {"message": "Quiz created"}

@router.put("/quizzes/{quiz_id}")
def update_quiz(quiz_id: int):
    return {"message": "Quiz updated", "quiz_id": quiz_id}

@router.delete("/quizzes/{quiz_id}")
def delete_quiz(quiz_id: int):
    return {"message": "Quiz deleted", "quiz_id": quiz_id}