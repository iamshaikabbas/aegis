from fastapi import APIRouter

from aegis.memory.conversation import conversation_memory
from aegis.models.chat import ChatRequest
from aegis.services.ai.service import ai_service

router = APIRouter(
    prefix="/api/v1/chat",
    tags=["AI"],
)


@router.post("")
def chat(request: ChatRequest):
    response = ai_service.chat(
        message=request.message,
        provider=request.provider,
    )

    conversation_memory.add_user(request.message)
    conversation_memory.add_assistant(response)

    return {
        "provider": request.provider or "ollama",
        "memory_size": len(conversation_memory.history()),
        "response": response,
    }