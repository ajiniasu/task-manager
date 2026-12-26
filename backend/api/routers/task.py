from api.dependencies import getTaskService
from fastapi import APIRouter, Depends
from schemas.task import Task, TaskCreate, TaskUpdate
from services.task import TaskService

router = APIRouter(prefix = "/tasks")


@router.get("")
def read_tasks(task_service: TaskService = Depends(getTaskService)) -> list[Task]:
    return task_service.listTasks()

@router.post("")
def create_task(
    payload: TaskCreate, 
    task_service: TaskService = Depends(getTaskService)
) -> Task:
    return task_service.createTask(task_create = payload)


@router.patch("/{task_id}")
def update_task(
    task_id: int, 
    payload: TaskUpdate, 
    task_service: TaskService = Depends(getTaskService)
) -> Task:
    return task_service.updateTask(task_id = task_id, task_update = payload)


@router.delete("/{task_id}")
def delete_task(
    task_id: int, 
    task_service: TaskService = Depends(getTaskService)
) -> None:
    return task_service.deleteTask(task_id = task_id)