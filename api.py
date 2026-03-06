from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
app = FastAPI()

class Todo(BaseModel):
    id: int
    title:str
    completed:bool = False

todos: List[Todo] = []

@app.get("/")
def ping():
    return {"message":"ping"}

@app.get("/todos")
def getAll():
    return todos

@app.post("/todos")
def createTodo(todo:Todo):
    todos.append(todo)
    return {"message":"added todo"}

@app.get("/todos/{id}")
def get(id:int): 
    t :Todo ={}
    for todo in todos:
        if (todo.id == id):
            t =todo
    return {"message":"added todo","data":t}


@app.delete("/todos/{id}")
def delete(id:int): 
    t :Todo ={}
    for index,todo in enumerate(todos):
        if (todo.id == id):
            t = todo
            todos.pop(index)
    return {"message":"deleted todo","data":t}


@app.put("/todos/{id}")
def update(id:int,updated:Todo): 
    t :Todo ={}
    for index,todo in enumerate(todos):
        if (todo.id == id):
            todos[index] = updated
    return {"message":"updated todo","data":updated}


@app.patch("/todos/{id}")
def completed(id:int): 
    for todo in (todos):
        if (todo.id == id):
            todo.completed= True
    return {"message":"completed todo"}

