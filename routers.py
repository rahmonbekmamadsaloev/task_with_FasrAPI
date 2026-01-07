from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_session
from schemas import UserCreate, UserOut, TaskCreate, TaskOut
from service import UserService, TaskService
from repositories import UserRepository, TaskRepository

from schemas import TaskUpdate


router = APIRouter()


def get_user_service():
    return UserService(UserRepository())


def get_task_service():
    return TaskService(TaskRepository())


@router.post("/users", response_model=UserOut)
async def create_user(
    data: UserCreate,
    session: AsyncSession = Depends(get_session),
    service: UserService = Depends(get_user_service),
):
    return await service.create(session, data.username, data.email)


@router.get("/users", response_model=list[UserOut])
async def get_users(
    session: AsyncSession = Depends(get_session),
    service: UserService = Depends(get_user_service),
):
    return await service.get_all(session)


@router.post("/tasks", response_model=TaskOut)
async def create_task(
    data: TaskCreate,
    session: AsyncSession = Depends(get_session),
    service: TaskService = Depends(get_task_service),
):
    return await service.create(
        session,
        data.title,
        data.description,
        data.user_id,
    )


@router.get("/tasks", response_model=list[TaskOut])
async def get_tasks(
    session: AsyncSession = Depends(get_session),
    service: TaskService = Depends(get_task_service),
):
    return await service.get_all(session)




@router.put("/tasks/{task_id}", response_model=TaskOut)
async def update_task(
    task_id: int,
    data: TaskUpdate,
    session: AsyncSession = Depends(get_session),
    service: TaskService = Depends(get_task_service),
):
    return await service.update(session, task_id, data)



@router.delete("/tasks/{task_id}")
async def delete_task(
    task_id: int,
    session: AsyncSession = Depends(get_session),
    service: TaskService = Depends(get_task_service),
):
    return await service.delete(session, task_id)
