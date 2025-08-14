import pytest
import httpx
from .main import app
from fastapi.testclient import TestClient
import pytest


client = TestClient(app)


@pytest.mark.asyncio
async def test_get_jokes():
    async with httpx.AsyncClient() as client:
        response = await client.get("https://v2.jokeapi.dev/joke/Programming")
        data = response.json()
    assert response.status_code == 200
    assert isinstance(data["id"], int) == True
    assert isinstance(data["flags"], dict) == True
