import os
from pydantic import BaseModel


class Settings(BaseModel):
    base_url: str = os.getenv("BASE_URL", "https://front.serverest.dev")
    browser: str = os.getenv("BROWSER", "chromium")
    headless: bool = os.getenv("HEADLESS", "true").lower() == "true"
    timeout: int = int(os.getenv("TIMEOUT", "30000"))


settings = Settings()