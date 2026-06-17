from fastapi import APIRouter

router = APIRouter()

@router.get("/notes")
def get_notes():
    return {"message": "All notes"}

@router.post("/notes")
def create_note():
    return {"message": "Note created"}

@router.put("/notes/{note_id}")
def update_note(note_id: int):
    return {"message": "Note updated", "note_id": note_id}

@router.delete("/notes/{note_id}")
def delete_note(note_id: int):
    return {"message": "Note deleted", "note_id": note_id}