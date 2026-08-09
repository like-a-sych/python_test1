from data_base import new_session, TasksTable
from schemas import STaskAdd, STask
from sqlalchemy import select

class TasksRepo:
    @classmethod
    async def add_task(cls, data: STaskAdd):
        async with new_session() as session:
            task_dict = data.model_dump()

            task = TasksTable(**task_dict)
            session.add(task)
            await session.flush()
            await session.commit()
            return {"id": task.id}

    @classmethod
    async def find_task(cls) -> list[STask]:
        async with new_session() as session:
            query = select(TasksTable)
            result = await session.execute(query)
            task_models = result.scalars().all()
            task_list = [STask.model_validate(task_model) for task_model in task_models]
            return task_list
