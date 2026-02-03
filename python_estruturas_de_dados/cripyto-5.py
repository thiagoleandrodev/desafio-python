# cripto5/
#   app/
#     main.py
#     core/
#       config.py
#       logger.py

#   routes/
#       analyze.py
# 
#   services/
#       ai_services.py
#       market_services.py
#       news_services.py
# 
#   models/
#       analyze.py

#   utils/
#       text.py

#   tests/

#   .env
#   .gitignore
#   requirements.txt
#   README.md








#   requirements.txt
# Txt
# fastapi
# uvicorn
# python-dotenv
# httpx


#   app/core/config.py
import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    APP_NAME = "Cripto5"
    VERSION = "0.1.0"
    ENV = os.getenv("ENV", "dev")
    # API_KEY: str = os.getenv("API_KEY")
    # DATABASE_URL: str = os.getenv("DATABASE_URL")

Settings = Settings()




# app/main.py
from fastapi import FastAPI
from app.core.config import settings
from app.routes.analyze import router as analyze_router

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION
)

app.include_router(analyze_router, prefix="/api")

@app.get("/")
def root():
    return {
        "app": settings.APP_NAME,
        "status": "online"
    }




#   app/routes/analyze.py
from fastapi import APIRouter
from app.models.analyze import AnalyzeRequest, AnalyzeResponse

router = APIRouter(tags=["analyze"])

@router.post("/analyze", response_model=AnalyzeResponse)
def analyze_data(request: AnalyzeRequest):
    return AnalyzeResponse(
        summary="Resposta simulada do Cripto-5",
        confidence="alta",
        sources=[]
    )