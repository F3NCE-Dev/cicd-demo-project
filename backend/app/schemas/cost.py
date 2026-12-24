from pydantic import BaseModel, Field, ConfigDict

class Cost(BaseModel):
    name: str = Field(min_length=1)
    cost: int = Field(gt=0)

    model_config = ConfigDict(from_attributes=True)

class CostResponse(BaseModel):
    id: int
    name: str
    cost: int

    model_config = ConfigDict(from_attributes=True)
