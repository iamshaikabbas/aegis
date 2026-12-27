from fastapi import APIRouter

router = APIRouter(prefix="/health", tags=["Health"])


@router.get("")
def health():
    return {
        "status": "healthy",
        "service": "aegis",
        "version": "0.1.0",
    }