from sqlalchemy.orm import Session
from models import ToDo

def get_all_todos(db:Session):
    return db.query(ToDo).all()
def get_todo(db:Session,todo_id:int):
    return db.query(ToDo).filter(ToDo.id==todo_id).first()

def create_todo(db:Session,todo:ToDo):
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return todo

def update_todo(db:Session,todo_id:int,updated_data:dict):
    todo=get_todo(db,todo_id)
    for key,value in updated_data.items():
        setattr(todo,key,value)
    db.commit()
    return todo      

def delete_todo(db:Session,todo_id:int):
    todo=get_todo(db,todo_id)
    db.delete(todo)
    db.commit()          