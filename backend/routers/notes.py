from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from models.note import Note

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/notes")
def get_notes(db: Session = Depends(get_db)):
    return db.query(Note).all()

@router.post("/notes")
def create_note(note: dict, db: Session = Depends(get_db)):
    new_note = Note(
        title=note.get("title"),
        content=note.get("content")
    )
    db.add(new_note)
    db.commit()
    db.refresh(new_note)
    return new_note

@router.put("/notes/{note_id}")
def update_note(note_id: int, note: dict, db: Session = Depends(get_db)):
    db_note = db.query(Note).filter(Note.id == note_id).first()
    if db_note:
        db_note.title = note.get("title")
        db_note.content = note.get("content")
        db.commit()
        db.refresh(db_note)
    return db_note

@router.delete("/notes/{note_id}")
def delete_note(note_id: int, db: Session = Depends(get_db)):
    db_note = db.query(Note).filter(Note.id == note_id).first()
    if db_note:
        db.delete(db_note)
        db.commit()
    return {"message": "Note deleted"}