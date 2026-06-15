from neo4j import AsyncGraphDatabase
from app.core.config import settings


class Neo4jDB:
    driver = None

    async def connect(self):
        self.driver = AsyncGraphDatabase.driver(
            settings.NEO4J_URI,
            auth=(settings.NEO4J_USERNAME, settings.NEO4J_PASSWORD)
        )
        print(f"Connected to Neo4j: {settings.NEO4J_URI}")

    async def disconnect(self):
        if self.driver:
            await self.driver.close()
            print("Disconnected from Neo4j")

    async def get_session(self):
        return self.driver.session()


neo4j = Neo4jDB()
