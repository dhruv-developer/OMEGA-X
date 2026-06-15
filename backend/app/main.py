from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.database.mongodb import mongodb
from app.database.neo4j import neo4j
from app.database.qdrant import qdrant
from app.database.redis import redis_db
from app.api.v1 import api_router
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    await mongodb.connect()
    await neo4j.connect()
    qdrant.connect()
    await redis_db.connect()
    
    # Create Qdrant collections
    await qdrant.create_collection("behavior_embeddings", vector_size=768)
    
    yield
    
    # Shutdown
    await mongodb.disconnect()
    await neo4j.disconnect()
    await redis_db.disconnect()


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Operational Malware Explainability and Generative Fraud Intelligence Platform",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API router
app.include_router(api_router, prefix=settings.API_V1_PREFIX)


@app.get("/")
async def root():
    return {
        "name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "description": "OMEGA-X - Autonomous Fraud Intelligence Platform"
    }


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
