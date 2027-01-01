from httpx import get

def get_city(params : dict):
    response = get("https://geocoding-api.open-meteo.com/v1/search",params=params, timeout=10.0)
    response.raise_for_status()
    return response.json()

def get_weather(latitude:float,longitude:float):
    params = {
    "latitude": latitude,
    "longitude": longitude,
    "current": "temperature_2m,relative_humidity_2m,wind_speed_10m"
    }   
    response = get("https://api.open-meteo.com/v1/forecast", params=params, timeout=10.0)
    response.raise_for_status()
    return response.json()