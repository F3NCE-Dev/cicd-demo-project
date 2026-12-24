from fastapi import APIRouter, status
from app.schemas.cost import Cost
from app.services.cost import CostService
from app.dependencies import DBSession

router = APIRouter(prefix="/costs", tags=["Costs"])

@router.get("")
async def get_costs(db: DBSession):
    service = CostService(db)
    return await service.get_costs()

@router.post("", status_code=status.HTTP_201_CREATED)
async def add_cost(data: Cost, db: DBSession):
    service = CostService(db)
    cost_id = await service.add_cost(data.name, data.cost)
    return {"message": f"Cost {cost_id} added successfully!"}

@router.delete("/{cost_id}")
async def delete_cost(cost_id: int, db: DBSession):
    service = CostService(db)
    await service.delete_cost(cost_id)
    return {"message": f"Cost {cost_id} deleted successfully!"}
