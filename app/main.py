import httpx, asyncio
from fastapi import FastAPI, Path, Query
from app.schemas import JokeTypeEnum, LanguageEnum
from typing import Annotated
import os
from dotenv import load_dotenv
from pydantic import Field


app = FastAPI(
    title="Simple FastAPI HTTP Requests App",
    description=(
        "This FastAPI application allows you to fetch current weather data for a given city and country "
        "using the OpenWeatherMap API, as well as retrieve jokes from JokeAPI based on category and language."
    ),
)
load_dotenv()


@app.get("/weather/{country}/{city}/{apikey}")
async def get_weather(
    country: Annotated[str,Field(max_length=50), Path(description="Country to be searched.")],
    city: Annotated[str,Field(max_length=50), Path(description="City to be searched.")],
    apikey: Annotated[str,Field(max_length=50), Path(description="API key to be able to make the request.")],
):
    """
    Fetch the current weather for a specific city and country using the OpenWeatherMap API.

    Args:
        country (str): The 2-letter country code (e.g., "RO" for Romania).
        city (str): The name of the city (e.g., "Galati").
        apikey (str): Your OpenWeatherMap API key.

    Returns:
        dict: A JSON response containing the current weather data for the specified city,
              as provided by the OpenWeatherMap API.

    Example:
        GET /weather/RO/Galati/your_api_key
    """
    url_weather = f"https://api.openweathermap.org/data/2.5/weather?q={city},{country}&appid={apikey}&units=metric"
    async with httpx.AsyncClient() as client:
        response = await client.get(url=url_weather)
        return response.json()


@app.get("/jokes/{category}")
async def get_jokes(
    category: Annotated[
        JokeTypeEnum,
        Path(
            description="You can choose from the following joke categories: Any, Programming, Misk, Dark, Pun, Spooky, Christmas."
        ),
    ],
    language: Annotated[
        LanguageEnum,
        Query(
            description="You can choose from the following languages: Czech, German, English, Spanish, French, Portuguese."
        ),
    ],
):
    """
    Fetch a joke from the JokeAPI for a specific category and language.

    Args:
        category (JokeTypeEnum): The category of the joke (e.g., Programming, Dark, Pun, etc.).
        language (LanguageEnum): The language of the joke (e.g., EN for English, FR for French).

    Returns:
        dict: A JSON response containing a joke from the specified category and language.

    Example:
        GET /jokes/Programming?language=EN
    """

    url_joke = f"https://v2.jokeapi.dev/joke/{category.value}?lang={language.name}"
    print(language)
    async with httpx.AsyncClient() as client:
        response = await client.get(url=url_joke)
        return response.json()


@app.get("/gathered")
async def gathered_coroutines():
    """
    Fetch weather and a joke concurrently using asynchronous HTTP requests.

    This endpoint gathers data from two external APIs in parallel:
    1. OpenWeatherMap API for the current weather in Galati, Romania.
    2. JokeAPI for a programming joke.

    Returns:
        dict: A dictionary containing:
            - "weather": JSON response from OpenWeatherMap API.
            - "joke": JSON response from JokeAPI.

    Example:
        GET /gathered
    """
    api_key = os.getenv("API_KEY")
    url_weather = f"https://api.openweathermap.org/data/2.5/weather?q=Galati,RO&appid={api_key}&units=metric"
    url_joke = f"https://v2.jokeapi.dev/joke/Programming"
    urls = [url_weather, url_joke]

    async def fetch(client, url):
        response = await client.get(url)
        return response.json()

    async with httpx.AsyncClient() as client:
        calls = [fetch(client, url) for url in urls]
        results = await asyncio.gather(*calls)
    return {"weather": results[0], "joke": results[1]}
