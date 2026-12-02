import os
from pathlib import Path
from uuid import UUID, uuid4

from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel, Field

VERSION = (Path(__file__).resolve().parents[1] / "VERSION").read_text().strip()


class TodoCreate(BaseModel):
    title: str = Field(min_length=1, max_length=120)
    description: str | None = None
    category: str = Field(default="general", min_length=1, max_length=40)


class Todo(TodoCreate):
    id: UUID
    done: bool = False


class TodoStatus(BaseModel):
    done: bool


def create_app() -> FastAPI:
    app = FastAPI(title="Task API", version=VERSION)
    todos: dict[UUID, Todo] = {}

    def find(todo_id: UUID) -> Todo:
        todo = todos.get(todo_id)
        if todo is None:
            raise HTTPException(404, "Task not found")
        return todo

    @app.get("/")
    def root():
        return {"version": VERSION, "docs": "/docs"}

    @app.get("/health")
    def health():
        return {"status": "ok", "environment": os.getenv("APP_ENV", "development")}

    @app.post("/todos", status_code=201)
    def create_todo(payload: TodoCreate) -> Todo:
        todo = Todo(id=uuid4(), **payload.model_dump())
        todos[todo.id] = todo
        return todo

    @app.get("/todos")
    def list_todos(category: str | None = None) -> list[Todo]:
        return [todo for todo in todos.values() if category is None or todo.category == category]

    @app.get("/todos/{todo_id}")
    def get_todo(todo_id: UUID) -> Todo:
        return find(todo_id)

    @app.patch("/todos/{todo_id}")
    def set_status(todo_id: UUID, payload: TodoStatus) -> Todo:
        todo = find(todo_id).model_copy(update={"done": payload.done})
        todos[todo_id] = todo
        return todo

    @app.delete("/todos/{todo_id}", status_code=204)
    def delete_todo(todo_id: UUID) -> Response:
        find(todo_id)
        del todos[todo_id]
        return Response(status_code=204)

    return app


app = create_app()
