from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from src.core.config import settings
from src.core.physics_engine import PhysicsEngine
from src.services.geo_weather import fetch_environmental_data
from src.services.crypto_service import fetch_market_telemetry

app = FastAPI(title="Scuderia Chronos HUD")
templates = Jinja2Templates(directory="src/ui/templates")


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(
        "dashboard.html",
        {
            "request": request,
            "location": settings.LOCATION_NAME,
        },
    )


@app.get("/api/telemetry")
async def api_telemetry():
    weather_raw = await fetch_environmental_data()
    physics = PhysicsEngine.compute_full_telemetry(
        settings.LATITUDE, settings.LONGITUDE, settings.ALTITUDE_M, weather_raw
    )
    markets = await fetch_market_telemetry()
    return {
        "physics": physics,
        "markets": markets,
    }
