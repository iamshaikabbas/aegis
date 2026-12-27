from fastapi import APIRouter

from aegis.ai.manager import ai_manager

router = APIRouter(
    prefix="/api/v1/models",
    tags=["Models"],
)


@router.get("")
def models():
    return {
        "default": "ollama",
        "providers": ai_manager.providers(),
    }