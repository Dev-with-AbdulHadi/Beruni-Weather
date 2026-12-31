from httpx import get

def get_city(params : dict):
    response = get("https://geocoding-api.open-meteo.com/v1/search",params=params)
    response.raise_for_status()
    return response.json()

def get_weather(city:dict):
    city = get_city({"name":"Multan","count":1})
    print(city["results"][0]["name"])
    print(city["results"][0]["latitude"])
    print(city["results"][0]["longitude"])