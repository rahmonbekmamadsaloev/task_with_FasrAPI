from sqlalchemy.ext.asyncio import AsyncSession

from repositories import UserRepository, TaskRepository
from models import Task

from schemas import TaskUpdate
from fastapi import HTTPException



class UserService:
    def __init__(self, repo: UserRepository):
        self.repo = repo

    async def create(self, session: AsyncSession, username: str, email: str):
        return await self.repo.create(session, username, email)

    async def get_all(self, session: AsyncSession):
        return await self.repo.get_all_users(session)


class TaskService:
    def __init__(self, repo: TaskRepository):
        self.repo = repo

    async def create(self, session: AsyncSession, title: str, description: str, user_id: int):
        task = Task(
            title=title,
            description=description,
            user_id=user_id
        )
        return await self.repo.create(session, task)

    async def get_all(self, session: AsyncSession):
        return await self.repo.get_all(session)
    
    async def update(
        self,
        session: AsyncSession,
        task_id: int,
        data: TaskUpdate,
    ):
        task = await self.repo.get_by_id(session, task_id)
        if not task:
            raise HTTPException(status_code=404, detail="Task not found")

        if data.title is not None:
            task.title = data.title
        if data.description is not None:
            task.description = data.description
        if data.completed is not None:
            task.completed = data.completed

        return await self.repo.update(session, task)

    async def delete(self, session: AsyncSession, task_id: int):
        task = await self.repo.get_by_id(session, task_id)
        if not task:
            raise HTTPException(status_code=404, detail="Task not found")

        await self.repo.delete(session, task)
        return {"detail": "Task deleted"}
