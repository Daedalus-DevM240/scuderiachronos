import aiohttp
from src.core.config import settings
from src.core.physics_engine import PhysicsEngine
from src.services.geo_weather import fetch_environmental_data
from src.services.crypto_service import fetch_market_telemetry


async def build_and_send_telemetry_report() -> None:
    weather_raw = await fetch_environmental_data()
    physics = PhysicsEngine.compute_full_telemetry(
        settings.LATITUDE, settings.LONGITUDE, settings.ALTITUDE_M, weather_raw
    )
    markets = await fetch_market_telemetry()

    geo = physics["geodesy"]
    atm = physics["atmosphere"]
    source_tag = "LIVE" if physics["weather_source"] == "live" else "RESPALDO"

    lines = [
        "🏎️ <b>SCUDERIA CHRONOS // TELEMETRY DISPATCH</b>",
        f"⏱ <code>{physics['timestamp_utc']}</code>",
        f"📍 <b>Sector:</b> {settings.LOCATION_NAME} <code>[{source_tag}]</code>",
        "━━━━━━━━━━━━━━━━━━━━━━",
        "🧭 <b>DETERMINANTES GEODÉSICAS</b>",
        f"• Lat / Lon: <code>{geo['latitude']}° / {geo['longitude']}°</code>",
        f"• Altitud / Gravedad: <code>{geo['altitude_m']}m | {geo['local_gravity_ms2']} m/s²</code>",
        f"• Coriolis (f): <code>{geo['coriolis_1e5_s']} ×10⁻⁵ s⁻¹</code>",
        "",
        "🌪 <b>FÍSICA ATMOSFÉRICA & PISTA</b>",
        f"• Temp / P. Rocío: <code>{atm['temp_c']}°C / {atm['dew_point_c']}°C</code>",
        f"• Humedad Relativa: <code>{atm['humidity_pct']}%</code>",
        f"• Presión Barométrica: <code>{atm['pressure_hpa']} hPa</code>",
        f"• Densidad Aire: <code>{atm['air_density_kgm3']} kg/m³ ({atm['isa_density_ratio_pct']}% ISA)</code>",
        f"• Viento: <code>{atm['wind_speed_kmh']} km/h @ {atm['wind_dir_deg']}°</code>",
        f"• Radiación Solar / UV: <code>{atm['solar_radiation_wm2']} W/m² | UV {atm['uv_index']}</code>",
        "━━━━━━━━━━━━━━━━━━━━━━",
        "📈 <b>MERCADOS & LIQUIDEZ (USD)</b>",
    ]

    if markets:
        for coin in markets:
            sym = str(coin.get("symbol", "")).upper()
            price = float(coin.get("current_price") or 0.0)
            chg = float(coin.get("price_change_percentage_24h") or 0.0)
            indicator = "🟢" if chg >= 0 else "🔴"
            lines.append(f"{indicator} <b>{sym}:</b> <code>${price:,.2f}</code> ({chg:+.2f}%)")
    else:
        lines.append("• <code>Sin datos de mercado en este ciclo</code>")

    lines.append("━━━━━━━━━━━━━━━━━━━━━━")
    lines.append(f"⚙️ <i>Próximo ciclo automático en {settings.INTERVAL_HOURS} horas.</i>")

    message = "\n".join(lines)

    if not settings.BOT_TOKEN or not settings.CHAT_ID:
        print("[WARN] Configura TELEGRAM_BOT_TOKEN y TELEGRAM_CHAT_ID en .env. Vista previa:\n")
        print(message)
        return

    url = f"https://api.telegram.org/bot{settings.BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": settings.CHAT_ID,
        "text": message,
        "parse_mode": "HTML",
    }
    timeout = aiohttp.ClientTimeout(total=15)
    try:
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.post(url, json=payload) as resp:
                if resp.status == 200:
                    print(f"[OK] Telemetría enviada a Telegram ({physics['timestamp_utc']})")
                else:
                    print(f"[ERR] Error enviando a Telegram ({resp.status}): {await resp.text()}")
    except Exception as exc:
        print(f"[ERR] Excepción al enviar mensaje a Telegram: {exc}")
