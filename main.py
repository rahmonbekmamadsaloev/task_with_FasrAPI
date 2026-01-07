from fastapi import FastAPI

from database import engine
from models import Base
from routers import router

app = FastAPI(title="Task Manager")


@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


app.include_router(router)
