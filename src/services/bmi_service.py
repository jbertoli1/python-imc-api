from src.repositories.bmi_repository import BmiRepository

class BmiService:
    def __init__(self, repository: BmiRepository):
        self.repository = repository
    
    @staticmethod
    def get_category(bmi_value: float) -> str:
        if bmi_value < 18.5:
            return "underweight"
        elif bmi_value < 25:
            return "normal_weight"
        elif bmi_value < 30:
            return "overweight"
        else:
            return "obese"
    
    async def calculate_and_save(self, weight: float, height: float) -> dict:
        bmi_value = weight / (height ** 2)
        category = self.get_category(bmi_value)
        bmi_rounded = round(bmi_value, 2)
        
        await self.repository.create(weight, height, bmi_rounded, category)
        
        return {
            "bmi": bmi_rounded,
            "category": category,
            "weight": weight,
            "height": height
        }
