import pytest_asyncio
from httpx import AsyncClient, ASGITransport
from app.main import app
from app.database import new_session
from app.models.cost import CostORM
from sqlalchemy import delete

@pytest_asyncio.fixture(autouse=True)
async def delete_test_costs():
    yield
    async with new_session() as session:
        await session.execute(delete(CostORM).where(CostORM.name == "test"))
        await session.commit()

async def create_test_cost(name: str = "Test", cost: int = 100):
    async with new_session() as session:
        test_cost = CostORM(name=name, cost=cost)
        session.add(test_cost)
        await session.commit()
        return test_cost.id

@pytest_asyncio.fixture()
async def async_client():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        yield client
