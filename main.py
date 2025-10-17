from fastapi import FastAPI
from app.routers import project, layer, feature_store
from app.database import engine, Base
import asyncio

app = FastAPI(title="Geo Feature Store")

app.include_router(project.router)
app.include_router(layer.router)
app.include_router(feature_store.router)

# Create tables on startup
@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
