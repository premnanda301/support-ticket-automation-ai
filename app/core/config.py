from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    environment: str = "development"

    database_url: str = "sqlite:///./tickets.db"

    openai_api_key: str | None = None

    openai_model: str = "gpt-4o-mini"

    email_mode: str = "console"

    smtp_host: str = ""

    smtp_port: int = 587

    smtp_username: str = ""

    smtp_password: str = ""

    email_from: str = "support@example.com"

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()