from typing import Annotated
from fastapi import APIRouter, Depends
from repo import TasksRepo
from schemas import STaskAdd, STaskId

router_task = APIRouter(
    prefix="/tasks",
)

@router_task.get("")
async def get_task() -> list[STaskAdd]:
    tasks = await TasksRepo.find_task()
    return {"tasks": tasks}

@router_task.post("")
async def add_task(
    task: Annotated[STaskAdd, Depends()]
) -> STaskId:
    task_id = await TasksRepo.add_task(task)
    return {"id": task_id}
