from pathlib import Path

import yaml
from dotenv import load_dotenv
from pydantic import BaseModel
from pydantic_settings import BaseSettings, SettingsConfigDict

load_dotenv("config/.env")


class AppConfig(BaseModel):
    name: str
    version: str
    environment: str
    debug: bool = False


class ServerConfig(BaseModel):
    host: str
    port: int


class LoggingConfig(BaseModel):
    level: str


class EnvSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file="config/.env",
        extra="ignore",
    )

    AEGIS_ENV: str = "development"


env = EnvSettings()


def deep_merge(base: dict, override: dict) -> dict:
    result = base.copy()

    for key, value in override.items():
        if (
            key in result
            and isinstance(result[key], dict)
            and isinstance(value, dict)
        ):
            result[key] = deep_merge(result[key], value)
        else:
            result[key] = value

    return result


base_cfg = yaml.safe_load(Path("config/config.yaml").read_text())

env_cfg = yaml.safe_load(
    Path(f"config/{env.AEGIS_ENV}.yaml").read_text()
)

cfg = deep_merge(base_cfg, env_cfg)


class Settings:
    def __init__(self):
        self.app = AppConfig(**cfg["app"])
        self.server = ServerConfig(**cfg["server"])
        self.logging = LoggingConfig(**cfg["logging"])
        self.env = env


settings = Settings()