from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from models.quiz import Quiz

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/quizzes")
def get_quizzes(db: Session = Depends(get_db)):
    return db.query(Quiz).all()

@router.post("/quizzes")
def create_quiz(quiz: dict, db: Session = Depends(get_db)):
    new_quiz = Quiz(
        question=quiz.get("question"),
        answer=quiz.get("answer"),
        note_id=quiz.get("note_id")
    )

    db.add(new_quiz)
    db.commit()
    db.refresh(new_quiz)

    return new_quiz

@router.put("/quizzes/{quiz_id}")
def update_quiz(quiz_id: int, quiz: dict, db: Session = Depends(get_db)):
    db_quiz = db.query(Quiz).filter(Quiz.id == quiz_id).first()

    if db_quiz:
        db_quiz.question = quiz.get("question")
        db_quiz.answer = quiz.get("answer")
        db.commit()
        db.refresh(db_quiz)

    return db_quiz

@router.delete("/quizzes/{quiz_id}")
def delete_quiz(quiz_id: int, db: Session = Depends(get_db)):
    db_quiz = db.query(Quiz).filter(Quiz.id == quiz_id).first()

    if db_quiz:
        db.delete(db_quiz)
        db.commit()

    return {"message": "Quiz deleted"}