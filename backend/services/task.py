from repositories.task import TaskRepository
from schemas.task import Task, TaskCreate, TaskUpdate
from sqlalchemy.orm import Session


class TaskService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.task_repository = TaskRepository(db)

    def listTasks(self) -> list[Task]:
        tasksORM = self.task_repository.getAll()
        return [Task.model_validate(task) for task in tasksORM]
    

    def createTask(self, task_create: TaskCreate) -> Task:
        taskORM = self.task_repository.create(title = task_create.title)
        self.db.commit()
        return Task.model_validate(taskORM)

    def updateTask(self,task_id: int, task_update: TaskUpdate) -> Task:
        taskUpdate = self.task_repository.getID(task_id = task_id)
        if task_update.title is not None:
                taskUpdate.title = task_update.title
        if task_update.completed is not None:
                taskUpdate.completed = task_update.completed
        self.db.commit()
        return Task.model_validate(taskUpdate)

    def deleteTask(self, task_id: int) -> Task:
        taskDelete = self.task_repository.getID(task_id = task_id)
        self.task_repository.delete(taskDelete)