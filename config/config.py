"""Optional logical runtime configuration."""
import os
from dataclasses import dataclass

@dataclass
class Settings:
    app_name: str = os.getenv("APP_NAME", "FastAPIDockerServiceAzureTEMPLATE")
    env: str = os.getenv("APP_ENV", "local")
    log_level: str = os.getenv("LOG_LEVEL", "info")

settings = Settings()
