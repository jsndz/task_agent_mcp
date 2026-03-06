from mcp.server.fastmcp import FastMCP
from pydantic import BaseModel
from typing import List
mcp = FastMCP("todo-mcp-server")
class Todo(BaseModel):
    id: int
    title:str
    completed:bool = False

todos: List[Todo] = []

@mcp.tool()
def get_all_todos():
    """
    Get all todos
    """
    return todos

@mcp.resource("todos://all")
def todos_resource():
    return todos

@mcp.tool()
def get_todo(id: int):
    """
    Get a specific todo by id
    """
    for todo in todos:
        if todo.id == id:
            return todo

    return {"error": "Todo not found"}


@mcp.tool()
def create_todo(id: int, title: str):
    """
    Create a new todo
    """

    for todo in todos:
        if todo.id == id:
            return {"error": "Todo with this ID already exists"}

    todo = Todo(id=id, title=title)
    todos.append(todo)

    return todo


@mcp.tool()
def delete_todo(id: int):
    """
    Delete a todo by id
    """

    for i, todo in enumerate(todos):
        if todo.id == id:
            deleted = todos.pop(i)
            return deleted

    return {"error": "Todo not found"}


@mcp.tool()
def complete_todo(id: int):
    """
    Mark a todo as completed
    """

    for todo in todos:
        if todo.id == id:
            todo.completed = True
            return todo

    return {"error": "Todo not found"}


@mcp.tool()
def get_pending_count():
    """
    Get number of pending todos
    """

    count = ([t for t in todos if not t.completed])

    return {
        "pending_tasks": count
    }


if __name__ == "__main__":
    mcp.run()