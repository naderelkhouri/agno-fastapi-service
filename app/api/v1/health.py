from fastapi import APIRouter
from datetime import datetime, timezone
from app.models.schemas import HealthResponse

router = APIRouter()

@router.get("/health", response_model=HealthResponse, tags=["Health"])
async def health_check():
    """
    Retorna o status de saúde da API.
    """
    return HealthResponse(
        status="healthy",
        service="Agno FastAPI AI Agents API",
        version="1.0.0",
        timestamp=datetime.now(timezone.utc).isoformat()
    )
