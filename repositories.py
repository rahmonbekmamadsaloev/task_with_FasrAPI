from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from models import User, Task


class UserRepository:

    async def create(self, session: AsyncSession, username: str, email: str):
        user = User(username=username, email=email)
        session.add(user)
        await session.commit()
        await session.refresh(user)
        return user

    async def get_all_users(self, session: AsyncSession):
        result = await session.execute(select(User))
        return result.scalars().all()


class TaskRepository:

    async def create(self, session: AsyncSession, task: Task):
        session.add(task)
        await session.commit()
        await session.refresh(task)
        return task

    async def get_all(self, session: AsyncSession):
        result = await session.execute(select(Task))
        return result.scalars().all()
    
    

    async def get_by_id(self, session: AsyncSession, task_id: int):
        result = await session.execute(
            select(Task).where(Task.id == task_id)
        )
        return result.scalar_one_or_none()

    async def update(self, session: AsyncSession, task: Task):
        session.add(task)
        await session.commit()
        await session.refresh(task)
        return task

    async def delete(self, session: AsyncSession, task: Task):
        await session.delete(task)
        await session.commit()
