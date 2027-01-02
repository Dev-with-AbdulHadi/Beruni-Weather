from fastapi.testclient import TestClient
import backend.route as route
from backend.main import app
import httpx

client = TestClient(app)

def test_city_weather(monkeypatch):
    def fake_get_city(params):
        return {
            "results": [{
                "name": "Multan",
                "latitude": 30.19,
                "longitude": 71.47
            }]
        }

    def fake_get_weather(latitude, longitude):
        return {
            "current": {
                "temperature_2m": 25.0,
                "relative_humidity_2m": 40,
                "wind_speed_10m": 12.0
            }
        }

    monkeypatch.setattr(route, "get_city", fake_get_city)
    monkeypatch.setattr(route, "get_weather", fake_get_weather)

    response = client.get("/weather/Multan")

    assert response.status_code == 200
    assert response.json()["name"] == "Multan"
    assert "temperature_2m" in response.json()["weather"]

def test_city_not_found(monkeypatch):
    monkeypatch.setattr(route,"get_city", lambda params: {"results":[]})
    response = client.get("/weather/unknowncity")

    assert response.status_code == 404
    assert response.json()["detail"] == "City not found"

def test_httpx_status_error(monkeypatch):
    def fake_get_city(params):
        request = httpx.Request("GET", "https://example.com")
        response = httpx.Response(500, request=request)

        raise httpx.HTTPStatusError(
            "Server Error",
            request=request,
            response=response
        )

    monkeypatch.setattr(route, "get_city", fake_get_city)
    response = client.get("/weather/Multan")

    assert response.status_code == 502
    assert response.json()["detail"] == "External API returned unsuccessful response."

def test_request_error(monkeypatch):
    def fake_get_city(params):
        request = httpx.Request("GET", "https://example.com")
        raise httpx.RequestError("Connection failed", request=request)

    monkeypatch.setattr(route, "get_city", fake_get_city)

    response = client.get("/weather/Multan")

    assert response.status_code == 502
    assert response.json()["detail"] == "Couldn't connect to external API."