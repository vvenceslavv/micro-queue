import asyncio
import uuid
from typing import Dict, Any

class TaskQueue:
    def __init__(self, concurrency: int = 3):
        self._queue: asyncio.Queue = asyncio.Queue()
        self._results: Dict[str, Any] = {}
        self._concurrency = concurrency
        self._workers = []

    async def start(self):
        # Arranca los workers concurrentes en background
        self._workers = [asyncio.create_task(self._worker()) for _ in range(self._concurrency)]

    async def enqueue(self, task_type: str, payload: dict) -> str:
        task_id = str(uuid.uuid4())
        self._results[task_id] = {"status": "queued", "payload": payload}
        await self._queue.put((task_id, task_type, payload))
        return task_id

    def get_status(self, task_id: str) -> dict:
        return self._results.get(task_id, {"status": "not_found"})

    async def _worker(self):
        while True:
            task_id, task_type, payload = await self._queue.get()
            self._results[task_id]["status"] = "processing"

            try:
                # Simulamos una tarea pesada de IO (e.g., procesamiento de imágenes o GIS)
                await asyncio.sleep(3)
                self._results[task_id]["status"] = "completed"
                self._results[task_id]["result"] = f"Processed {task_type} successfully"
            except Exception as e:
                self._results[task_id]["status"] = "failed"
                self._results[task_id]["error"] = str(e)
            finally:
                self._queue.task_done()

    async def stop(self):
        for worker in self._workers:
            worker.cancel()
        await asyncio.gather(*self._workers, return_exceptions=True)

# Instancia global del manejador
global_queue = TaskQueue(concurrency=2)
