# Simple FastAPI HTTP Requests App

This is a **FastAPI** application that demonstrates how to make asynchronous HTTP requests to external APIs.  
It provides three endpoints:

1. Fetch current weather data for a specific city and country from the **OpenWeatherMap API**.
2. Fetch a joke from the **JokeAPI** by category and language.
3. Fetch both weather data and a joke **concurrently** using asynchronous gathering.

---

## Features

- **Asynchronous HTTP requests** using [`httpx`](https://www.python-httpx.org/)
- **Environment variable support** using [`python-dotenv`](https://pypi.org/project/python-dotenv/)
- **Enum-based validation** for joke categories and languages
- **Interactive API documentation** with Swagger UI and ReDoc

---

## Requirements

- Python 3.10+
- FastAPI
- HTTPX
- python-dotenv
