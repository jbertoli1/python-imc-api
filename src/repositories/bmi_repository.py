from sqlalchemy.ext.asyncio import AsyncSession
from src.models.bmi_record import BmiRecord

class BmiRepository:
    def __init__(self, session: AsyncSession):
        self.session = session
    
    async def create(self, weight: float, height: float, bmi: float, category: str) -> BmiRecord:
        bmi_record = BmiRecord(
            weight=weight,
            height=height,
            bmi=bmi,
            category=category
        )
        self.session.add(bmi_record)
        await self.session.commit()
        await self.session.refresh(bmi_record)
        return bmi_record
