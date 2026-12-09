import aiohttp
from src.core.config import settings


async def fetch_market_telemetry() -> list[dict]:
    if not settings.CRYPTO_ASSETS:
        return []
    ids = ",".join(settings.CRYPTO_ASSETS)
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {
        "vs_currency": "usd",
        "ids": ids,
        "order": "market_cap_desc",
        "sparkline": "false",
        "price_change_percentage": "24h",
    }
    timeout = aiohttp.ClientTimeout(total=15)
    try:
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(url, params=params) as resp:
                if resp.status == 200:
                    payload = await resp.json()
                    return payload if isinstance(payload, list) else []
                print(f"[WARN] CoinGecko respondió con estado {resp.status}")
                return []
    except Exception as exc:
        print(f"[WARN] Error consultando CoinGecko: {exc}")
        return []
