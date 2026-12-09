import os
from dotenv import load_dotenv

load_dotenv()


def _parse_crypto_assets(raw: str) -> list[str]:
    items = [item.strip().lower() for item in raw.split(",") if item.strip()]
    return items if items else ["bitcoin", "ethereum"]


class Settings:
    BOT_TOKEN: str = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
    CHAT_ID: str = os.getenv("TELEGRAM_CHAT_ID", "").strip()
    LATITUDE: float = float(os.getenv("LATITUDE", "10.9685"))
    LONGITUDE: float = float(os.getenv("LONGITUDE", "-74.7813"))
    ALTITUDE_M: float = float(os.getenv("ALTITUDE_M", "18.0"))
    LOCATION_NAME: str = os.getenv("LOCATION_NAME", "Sector Base").strip()
    CRYPTO_ASSETS: list[str] = _parse_crypto_assets(
        os.getenv("CRYPTO_ASSETS", "bitcoin,ethereum")
    )
    INTERVAL_HOURS: int = int(os.getenv("REPORT_INTERVAL_HOURS", "14"))
    PORT: int = int(os.getenv("DASHBOARD_PORT", "8080"))


settings = Settings()
