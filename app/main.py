from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.api.v1.endpoints import router
from app.core.queue import global_queue

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Lógica de encendido del Worker Pool
    await global_queue.start()
    yield
    # Lógica de apagado limpio (Graceful Shutdown)
    await global_queue.stop()

app = FastAPI(title="Micro Queue Service", lifespan=lifespan)
app.include_router(router, prefix="/api/v1")
