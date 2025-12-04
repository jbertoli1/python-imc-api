from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from src.requests.bmi.store_bmi_request import StoreBmiRequest
from src.services.bmi_service import BmiService
from src.repositories.bmi_repository import BmiRepository
from src.database import get_session

router = APIRouter(prefix="/bmi", tags=["BMI"])

@router.post("/calculate")
async def calculate_bmi(data: StoreBmiRequest, session: AsyncSession = Depends(get_session)):
    repository = BmiRepository(session)
    service = BmiService(repository)
    return await service.calculate_and_save(data.weight, data.height)
    