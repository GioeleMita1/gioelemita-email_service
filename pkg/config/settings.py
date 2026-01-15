
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    SENDER_EMAIL: str
    SMTP_SERVER: str
    SMTP_PORT: int
    SMTP_USER: str
    SMTP_PASSWORD: str

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
