from pydantic import BaseModel


class SessionChatRequest(BaseModel):
    session_id: str
    message: str
    provider: str | None = None