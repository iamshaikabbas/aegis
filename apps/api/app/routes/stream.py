from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

from aegis.services.ai.service import ai_service

router = APIRouter(
    prefix="/api/v1/stream",
    tags=["Streaming"],
)


class StreamRequest(BaseModel):
    message: str
    provider: str | None = None


@router.post("")
def stream(request: StreamRequest):
    return StreamingResponse(
        ai_service.stream(
            message=request.message,
            provider=request.provider,
        ),
        media_type="text/plain",
    )