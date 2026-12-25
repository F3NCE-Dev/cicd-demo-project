from app.database import Base
from sqlalchemy.orm import mapped_column, Mapped

class CostORM(Base):
    __tablename__ = "costs"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(nullable=False)
    cost: Mapped[int] = mapped_column(nullable=False)
