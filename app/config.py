import os
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    OPENAI_API_KEY: str
    TAVILY_API_KEY: str

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

# To load the settings:
# try:
#     settings = Settings()
# except ValueError as e:
#     print("Missing required environment variables:", e)
#     settings = None
