import os
from motor.motor_asyncio import AsyncIOMotorClient
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    mongodb_url: str = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
    database_name: str = os.getenv("DATABASE_NAME", "white_room_db")
    cors_origins: list[str] = os.getenv(
        "CORS_ORIGINS", "http://localhost:3000,http://localhost:5173"
    ).split(",")

    class Config:
        env_file = ".env"


settings = Settings()

# MongoDB Client
client = AsyncIOMotorClient(settings.mongodb_url)
db = client[settings.database_name]

# Collections
candidates_collection = db["candidates"]
missions_collection = db["missions"]
analytics_collection = db["analytics"]


async def get_db():
    return db
