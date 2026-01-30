from typing import Annotated, Optional
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import (
    PostgresDsn, 
    RedisDsn, 
    MongoDsn,
    SecretStr,
    Field
)


SecretInt = Annotated[int, Field(repr=False)]


class Settings(BaseSettings):

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # Bot
    api_id: SecretInt = Field(..., alias="API_ID")
    api_hash: SecretStr = Field(..., alias="API_HASH")
    bot_token: SecretStr = Field(..., alias="BOT_TOKEN")

    # Databases
    postgras_dsn: Optional[PostgresDsn] = Field(None, alias="POSTGRES_DSN")
    redis_dsn: RedisDsn = Field(..., alias="REDIS_DSN")
    mongo_dsn: Optional[MongoDsn] = Field(None, alias="MONGO_DSN")

    # info
    creator_user_id: SecretInt = Field(..., alias="CREATOR_USER_ID")
    admins: list[SecretInt] = Field(default_factory=list, alias="ADMINS")
    log_chat: Optional[SecretInt] = Field(None, alias="SUPPORT_CHAT")
