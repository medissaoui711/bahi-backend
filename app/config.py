from typing import Any

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "xiaozhi-backend"
    app_env: str = "development"
    debug: bool = False

    DATABASE_URL: str = "postgresql+asyncpg://xiaozhi:xiaozhi123@localhost:5432/xiaozhi"
    DATABASE_URL_SYNC: str = "postgresql://xiaozhi:xiaozhi123@localhost:5432/xiaozhi"
    REDIS_URL: str = "redis://localhost:6379/0"

    SECRET_KEY: str = Field("your-secret-key-change-in-production", min_length=16)
    jwt_algorithm: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    MQTT_BROKER_URL: str = "mqtt.xiaozhi.tn"
    MQTT_PORT: int = 8883
    MQTT_USERNAME: str = ""
    MQTT_PASSWORD: str = ""

    EMBEDDING_MODEL: str = "paraphrase-multilingual-MiniLM-L12-v2"
    EMBEDDING_DIMENSION: int = 384

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    @field_validator("debug", mode="before")
    @classmethod
    def parse_debug(cls, value: Any) -> Any:
        if isinstance(value, str) and value.lower() in {"release", "prod", "production"}:
            return False
        return value

    @property
    def database_url(self) -> str:
        return self.DATABASE_URL

    @property
    def database_url_sync(self) -> str:
        return self.DATABASE_URL_SYNC

    @property
    def redis_url(self) -> str:
        return self.REDIS_URL

    @property
    def jwt_secret_key(self) -> str:
        return self.SECRET_KEY

    @property
    def access_token_expire_minutes(self) -> int:
        return self.ACCESS_TOKEN_EXPIRE_MINUTES

    @property
    def mqtt_broker_host(self) -> str:
        return self.MQTT_BROKER_URL

    @property
    def mqtt_broker_port(self) -> int:
        return self.MQTT_PORT

    @property
    def embedding_dimension(self) -> int:
        return self.EMBEDDING_DIMENSION


settings = Settings()
