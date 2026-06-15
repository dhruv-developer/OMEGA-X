import redis.asyncio as redis
from app.core.config import settings


class RedisDB:
    client = None

    async def connect(self):
        self.client = redis.from_url(settings.REDIS_URL)
        await self.client.ping()
        print(f"Connected to Redis: {settings.REDIS_URL}")

    async def disconnect(self):
        if self.client:
            await self.client.close()
            print("Disconnected from Redis")

    async def get(self, key: str):
        return await self.client.get(key)

    async def set(self, key: str, value: str, ex: int = None):
        return await self.client.set(key, value, ex=ex)

    async def delete(self, key: str):
        return await self.client.delete(key)

    async def exists(self, key: str):
        return await self.client.exists(key)


redis_db = RedisDB()
