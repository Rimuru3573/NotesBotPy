from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    bot: str
    db_url: str = "sqlite+aiosqlite:///./database.db"
    proxy: str | None = None

settings = Settings()