from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
from models import ToDo
from crud import get_all_todos, get_todo, create_todo, update_todo, delete_todo
from pydantic import BaseModel

app = FastAPI()
Base.metadata.create_all(bind=engine)

class ToDoCreate(BaseModel):
    title: str
    description: str = ""
    completed: bool = False

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/todos")
def read_todos(db: Session = Depends(get_db)):
    return get_all_todos(db)

@app.get("/todos/{todo_id}")
def read_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = get_todo(db, todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="ToDo not found")
    return todo

@app.post("/todos")
def create_new_todo(todo: ToDoCreate, db: Session = Depends(get_db)):
    new_todo = ToDo(**todo.dict())
    return create_todo(db, new_todo)

@app.put("/todos/{todo_id}")
def update_existing_todo(todo_id: int, todo: ToDoCreate, db: Session = Depends(get_db)):
    return update_todo(db, todo_id, todo.dict())
@app.get("/")
def homepage():
    return "started"
@app.post("/todos/delete/{todo_id}")
def delete_exisiting_todo(todo_id:int,db:Session=Depends(get_db)):
       return delete_todo(db,todo_id)