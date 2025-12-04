from fastapi import FastAPI
from src.config import config
from src.routes.bmi import router as bmi_router

ENVIRONMENT = config.ENVIRONMENT

app = FastAPI(
    docs_url="/docs" if ENVIRONMENT == "development" else None,
    redoc_url="/redoc" if ENVIRONMENT == "development" else None,
    openapi_url="/openapi.json" if ENVIRONMENT == "development" else None,
)

app.include_router(bmi_router)

@app.get("/")
async def root():
    return { "message": "Ok" }