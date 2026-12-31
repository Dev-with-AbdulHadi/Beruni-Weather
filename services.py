from httpx import get

def get_city(params : dict):
    response = get("https://geocoding-api.open-meteo.com/v1/search",params=params)
    response.raise_for_status()
    return response.json()
