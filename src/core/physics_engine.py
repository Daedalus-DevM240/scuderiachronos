import math
from datetime import datetime, timezone


class PhysicsEngine:
    @staticmethod
    def calculate_local_gravity(lat_deg: float, alt_m: float) -> float:
        """Fórmula de Somigliana (WGS84) + corrección por aire libre."""
        lat_rad = math.radians(lat_deg)
        sin2 = math.sin(lat_rad) ** 2
        sin2_2 = math.sin(2 * lat_rad) ** 2
        g_0 = 9.780327 * (1 + 0.0053024 * sin2 - 0.0000058 * sin2_2)
        g_local = g_0 - (3.086e-6 * alt_m)
        return round(g_local, 6)

    @staticmethod
    def calculate_dew_point(temp_c: float, rh_percent: float) -> float:
        """Aproximación de Magnus-Tetens para el punto de rocío (°C)."""
        a = 17.27
        b = 237.7
        rh_clamped = max(min(float(rh_percent), 100.0), 1.0)
        alpha = ((a * float(temp_c)) / (b + float(temp_c))) + math.log(rh_clamped / 100.0)
        dew_point = (b * alpha) / (a - alpha)
        return round(dew_point, 2)

    @staticmethod
    def calculate_air_density(temp_c: float, pressure_hpa: float, dew_point_c: float) -> float:
        """Densidad del aire húmedo (kg/m³) usando presión de vapor de saturación."""
        temp_k = float(temp_c) + 273.15
        pressure_pa = float(pressure_hpa) * 100.0
        e_s = 610.78 * math.exp((17.27 * float(dew_point_c)) / (float(dew_point_c) + 237.3))
        p_dry = max(pressure_pa - e_s, 0.0)
        r_dry = 287.058
        r_vapor = 461.495
        rho = (p_dry / (r_dry * temp_k)) + (e_s / (r_vapor * temp_k))
        return round(rho, 4)

    @staticmethod
    def calculate_coriolis_parameter(lat_deg: float) -> float:
        """Parámetro de Coriolis f = 2 * Omega * sin(lat) escalado x10^-5 s^-1."""
        omega = 7.2921159e-5
        f = 2 * omega * math.sin(math.radians(lat_deg))
        return round(f * 1e5, 4)

    @classmethod
    def compute_full_telemetry(
        cls, lat: float, lon: float, alt: float, weather: dict | None
    ) -> dict:
        w = weather or {}
        has_live_weather = bool(w)
        temp = float(w.get("temperature_2m", 28.0))
        rh = float(w.get("relative_humidity_2m", 75.0))
        pressure = float(w.get("surface_pressure", 1011.0))
        wind_speed = float(w.get("wind_speed_10m", 0.0))
        wind_dir = float(w.get("wind_direction_10m", 0.0))
        uv_index = float(w.get("uv_index", 0.0))
        solar_rad = float(w.get("shortwave_radiation", 0.0))

        dew_point = cls.calculate_dew_point(temp, rh)
        air_density = cls.calculate_air_density(temp, pressure, dew_point)
        gravity = cls.calculate_local_gravity(lat, alt)
        coriolis = cls.calculate_coriolis_parameter(lat)
        isa_ratio = round((air_density / 1.225) * 100, 2)

        return {
            "timestamp_utc": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
            "weather_source": "live" if has_live_weather else "fallback_baseline",
            "geodesy": {
                "latitude": lat,
                "longitude": lon,
                "altitude_m": alt,
                "local_gravity_ms2": gravity,
                "coriolis_1e5_s": coriolis,
            },
            "atmosphere": {
                "temp_c": temp,
                "humidity_pct": rh,
                "dew_point_c": dew_point,
                "pressure_hpa": pressure,
                "air_density_kgm3": air_density,
                "isa_density_ratio_pct": isa_ratio,
                "wind_speed_kmh": wind_speed,
                "wind_dir_deg": wind_dir,
                "uv_index": uv_index,
                "solar_radiation_wm2": solar_rad,
            },
        }
