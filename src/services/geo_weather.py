import aiohttp
from src.core.config import settings


async def fetch_environmental_data() -> dict:
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": settings.LATITUDE,
        "longitude": settings.LONGITUDE,
        "current": [
            "temperature_2m",
            "relative_humidity_2m",
            "surface_pressure",
            "wind_speed_10m",
            "wind_direction_10m",
            "uv_index",
            "shortwave_radiation",
        ],
        "timezone": "auto",
    }
    timeout = aiohttp.ClientTimeout(total=15)
    try:
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(url, params=params) as resp:
                if resp.status == 200:
                    data = await resp.json()
                    return data.get("current", {}) or {}
                print(f"[WARN] Open-Meteo respondió con estado {resp.status}")
                return {}
    except Exception as exc:
        print(f"[WARN] Error consultando Open-Meteo: {exc}")
        return {}
