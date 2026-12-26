from dataclasses import dataclass

@dataclass
class Settings:
    DATABASE_URL: str
    allow_origin: list[str] 


def getSettings():
    return Settings(
        DATABASE_URL = "postgresql+psycopg://postgres:123456@127.0.0.1:5432/task-manager",
        allow_origin = ["http://localhost:3000"]
    )