from models.task import TaskORM
from sqlalchemy import select
from sqlalchemy.orm import Session


class TaskRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def getAll(self) -> list[TaskORM]:
        return self.db.scalars(select(TaskORM)).all()

    def getID(self, task_id: int) -> TaskORM:
        return self.db.get(TaskORM, task_id)

    def create(self, title: str) -> TaskORM:
        new_task = TaskORM(title = title, completed = False)
        self.db.add(new_task)
        self.db.commit()
        return new_task

    def delete(self, TaskORM) -> None:
        self.db.delete(TaskORM)
        self.db.commit()