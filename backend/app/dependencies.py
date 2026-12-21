from fastapi import Depends
from app.database import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Annotated

DBSession = Annotated[AsyncSession, Depends(get_db)]
