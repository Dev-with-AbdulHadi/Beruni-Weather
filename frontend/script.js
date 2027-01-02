
const form        = document.querySelector("#weather-form");
const cityinput   = document.querySelector("#city");
const temperature = document.querySelector("#temperature") ?? "Unavailable";
const humidity    = document.querySelector("#humidity") ?? "Unavailable";
const windspeed   = document.querySelector("#windspeed") ?? "Unavailable";

const API_URL = "http://127.0.0.1:8000";

form.addEventListener("submit", async function (event) {
    event.preventDefault();

    const cityname = cityinput.value;
    const response = await fetch(`${API_URL}/weather/${encodeURIComponent(cityname)}`);

    const data = await response.json();
    console.log(data)
})