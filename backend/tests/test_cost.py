import pytest
from conftest import create_test_cost
from httpx import AsyncClient
from app.database import new_session
from app.models.cost import CostORM
from sqlalchemy import select

@pytest.mark.asyncio
async def test_add_cost(async_client: AsyncClient):
    response = await async_client.post("/costs", json={"name": "test", "cost": 100})
    assert response.status_code == 201

@pytest.mark.asyncio
async def test_delete_cost(async_client: AsyncClient):
    created_id = await create_test_cost(name="Test", cost=100)

    delete_response = await async_client.delete(f"/costs/{created_id}")
    assert delete_response.status_code == 200

    async with new_session() as session:
        result = await session.execute(
            select(CostORM).where(CostORM.id == created_id)
        )
        assert result.scalar_one_or_none() is None

    second_delete = await async_client.delete(f"/costs/{created_id}")
    assert second_delete.status_code == 404

@pytest.mark.asyncio
async def test_get_costs(async_client: AsyncClient):
    response = await async_client.get("/costs")
    assert response.status_code == 200
