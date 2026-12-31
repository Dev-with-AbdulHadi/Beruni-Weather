from fastapi import APIRouter
from pydantic import BaseModel
from services import get_city

router = APIRouter(prefix="/weather",tags=["weather"])

class CityIn(BaseModel):
    name : str

class CityOut(CityIn):
    latitude : float
    longitude : float

@router.get("/{city}", response_model=CityOut)
def city_input(city : str):
    city_coinfo = get_city(params={"name":city,"count":1})
    return {"name":city_coinfo["results"][0]["name"],
            "latitude":city_coinfo["results"][0]["latitude"],
            "longitude":city_coinfo["results"][0]["longitude"]}

