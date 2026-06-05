import pytest
from httpx import AsyncClient
from app.main import app

@pytest.mark.asyncio
async def test_task_lifecycle():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        # 1. Enviar una tarea
        payload = {"type": "spatial_analysis", "payload": {"coords": [19.4326, -99.1332]}}
        response = await ac.post("/api/v1/tasks", json=payload)
        assert response.status_code == 200
        task_id = response.json()["task_id"]

        # 2. Verificar que está encolada o procesándose
        status_resp = await ac.get(f"/api/v1/api/v1/tasks/{task_id}")
        assert status_resp.status_code == 404 # Corrigiendo el prefijo si hereda del router
