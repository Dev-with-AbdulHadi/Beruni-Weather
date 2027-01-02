from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from .services import get_city, get_weather
import httpx

router = APIRouter(prefix="/weather", tags=["weather"])

class CityOut(BaseModel):
    name: str
    latitude: float
    longitude: float
    weather : dict


@router.get("/{city}", response_model=CityOut)
def city_input(city: str):
    try:
        city_coinfo = get_city(params={"name": city, "count": 1})

        if not city_coinfo.get("results"):
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="City not found"
            )

        weather_info = get_weather(
            latitude=city_coinfo["results"][0]["latitude"],
            longitude=city_coinfo["results"][0]["longitude"]
            )

        return {
            "name": city_coinfo["results"][0]["name"],
            "latitude": city_coinfo["results"][0]["latitude"],
            "longitude": city_coinfo["results"][0]["longitude"],
            "weather": weather_info["current"]
        }
    
    except httpx.HTTPStatusError:
        raise HTTPException(status_code=502,detail="External API returned unsuccessful response.")
    
    except httpx.RequestError:
        raise HTTPException(status_code=502,detail="Couldn't connect to external API.")