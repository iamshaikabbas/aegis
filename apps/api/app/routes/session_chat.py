from fastapi import APIRouter

from aegis.memory.session import session_manager
from aegis.models.session_chat import SessionChatRequest
from aegis.services.chat.service import chat_service

router = APIRouter(
    prefix="/api/v1/session",
    tags=["Session"],
)


@router.post("/chat")
def session_chat(request: SessionChatRequest):
    response = chat_service.chat(
        session_id=request.session_id,
        message=request.message,
        provider=request.provider,
    )

    memory = session_manager.get(request.session_id)

    return {
        "session": request.session_id,
        "provider": request.provider or "ollama",
        "messages": len(memory.history()),
        "response": response,
    }