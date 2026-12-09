cat <<'EOF' > main.py
import asyncio
import uvicorn
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from src.core.config import settings
from src.services.telegram_bot import build_and_send_telemetry_report
from src.ui.app import app


async def main() -> None:
    scheduler = AsyncIOScheduler()
    scheduler.add_job(
        build_and_send_telemetry_report,
        "interval",
        hours=settings.INTERVAL_HOURS,
        id="telemetry_14h_job",
        replace_existing=True,
    )
    scheduler.start()

    print(
        f"[INIT] Ejecutando reporte inicial y programando ciclo cada {settings.INTERVAL_HOURS} horas..."
    )
    await build_and_send_telemetry_report()

    config = uvicorn.Config(app, host="0.0.0.0", port=settings.PORT, log_level="warning")
    server = uvicorn.Server(config)
    print(f"[HUD] Interfaz Ferrari-Rolex disponible en http://localhost:{settings.PORT}")
    await server.serve()


if __name__ == "__main__":
    asyncio.run(main())
