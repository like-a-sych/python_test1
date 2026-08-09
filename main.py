from fastapi import FastAPI
from contextlib import asynccontextmanager
from data_base import create_tables, drop_tables

from router import router_task

@asynccontextmanager
async def lifespan(app: FastAPI):
    await drop_tables()
    print('База очищена')
    await create_tables()
    print('База готова')
    yield
    print('Выключение')
app = FastAPI(lifespan=lifespan)
app.include_router(router_task)
