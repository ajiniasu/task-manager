from services.task import TaskService
from sqlalchemy.orm import Session
from db.session import get_db
from fastapi import Depends


def getTaskService(db: Session = Depends(get_db)):
    return TaskService(db)