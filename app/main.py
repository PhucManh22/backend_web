from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from .database import Base, engine, SessionLocal
from .models import Note
from .schemas import NoteCreate

Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI + SQLite")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/notes")
def create_note(note: NoteCreate, db: Session = Depends(get_db)):
    new_note = Note(content=note.content)
    db.add(new_note)
    db.commit()
    db.refresh(new_note)
    return new_note

@app.get("/notes")
def list_notes(db: Session = Depends(get_db)):
    return db.query(Note).all()
