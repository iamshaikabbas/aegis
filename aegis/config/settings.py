from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    default_provider: str = "ollama"
    default_model: str = "llama3.2:3b"

    class Config:
        env_file = ".env"


settings = Settings()