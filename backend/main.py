from contextlib import asynccontextmanager

from api.routers.task import router as taskRouter
from db.session import engine
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models.base import Base


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind = engine)
    yield


app = FastAPI(lifespan=lifespan)
app.include_router(router = taskRouter)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)
