from typing import Optional
from sqlmodel import Field, SQLModel
import sqlmodel


# Модель для створення завдання (тільки Pydantic, без таблиці)
class TaskCreate(SQLModel):
    title: str
    description: Optional[str] = None


# Модель завдання з таблицею (Pydantic + SQLAlchemy)
class Task(TaskCreate, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    is_completed: bool = Field(default=False)


# Модель для відповіді API (тільки Pydantic, для читання)
class TaskRead(Task):
    pass
