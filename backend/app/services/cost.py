from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.cost import CostORM
from app.schemas.cost import CostResponse

class CostService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_costs(self):
        result = await self.db.execute(select(CostORM))
        costs = result.scalars().all()

        return [
            CostResponse.model_validate(cost)
            for cost in costs
        ]

    async def add_cost(self, name: str, cost: int):
        new_cost = CostORM(name=name, cost=cost)

        self.db.add(new_cost)

        await self.db.commit()
        return new_cost.id

    async def delete_cost(self, cost_id: int):
        result = await self.db.execute(select(CostORM).where(CostORM.id == cost_id))
        cost = result.scalar_one_or_none()

        if not cost:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="cost not found")

        await self.db.delete(cost)
        await self.db.commit()
