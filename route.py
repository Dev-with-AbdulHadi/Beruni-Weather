from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class CityIn(BaseModel):
    name : str

class CityOut(CityIn):
    latitude : float
    longitude : float

@app.get("/weather/{city}")
def city_input(city : str ):
    return city
