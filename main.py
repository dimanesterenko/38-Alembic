from fastapi import FastAPI, Depends, HTTPException
from sqlmodel import select
from sqlalchemy.ext.asyncio import AsyncSession

from db import get_session, engine
from models import Task, TaskCreate, TaskRead
import sqlmodel

app = FastAPI(title="Tasks API")


@app.post("/tasks/", response_model=TaskRead)
async def create_task(task: TaskCreate, session: AsyncSession = Depends(get_session)):
    db_task = Task(title=task.title, description=task.description)
    session.add(db_task)
    await session.commit()
    await session.refresh(db_task)
    return db_task


@app.get("/tasks/", response_model=list[TaskRead])
async def read_tasks(session: AsyncSession = Depends(get_session)):
    result = await session.execute(select(Task))
    return result.scalars().all()


@app.patch("/tasks/{task_id}", response_model=TaskRead)
async def update_task(task_id: int, session: AsyncSession = Depends(get_session)):
    task = await session.get(Task, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    task.is_completed = True
    await session.commit()
    await session.refresh(task)
    return task
