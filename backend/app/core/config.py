import os
from dataclasses import dataclass
from dotenv import load_dotenv

# load .env dari folder backend
load_dotenv(dotenv_path=os.path.join(os.path.dirname(os.path.dirname(__file__)), "..", ".env"))

@dataclass
class Settings:
    app_name: str = os.getenv("APP_NAME", "KajiKode")
    openai_api_key: str | None = os.getenv("OPENAI_API_KEY")

settings = Settings()
