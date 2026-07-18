import requests
# Mapping of WMO weather codes to descriptions
WMO_CODES = {
    0: "a clear sky", 1: "mainly clear skies", 2: "partly cloudy skies", 3: "an overcast sky",
    45: "fog", 48: "depositing rime fog",
    51: "light drizzle", 53: "moderate drizzle", 55: "dense drizzle",
    56: "light freezing drizzle", 57: "dense freezing drizzle",
    61: "a slight rain", 63: "a moderate rain", 65: "a heavy rain",
    66: "light freezing rain", 67: "heavy freezing rain",
    71: "a slight snow fall", 73: "a moderate snow fall", 75: "a heavy snow fall",
    77: "snow grains",
    80: "slight rain showers", 81: "moderate rain showers", 82: "violent rain showers",
    85: "slight snow showers", 86: "heavy snow showers",
    95: "a thunderstorm",
    96: "a thunderstorm with slight hail", 99: "a thunderstorm with heavy hail"
}

def get_weather(city: str) -> str:
    """
    Fetches weather data using the key-less Open-Meteo API.
    It first performs geocoding to find the city's coordinates.
    """
    try:
        # Step 1: Geocoding - Convert city name to latitude and longitude
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"
        geo_params = {"name": city, "count": 1, "language": "en", "format": "json"}
        geo_response = requests.get(geo_url, params=geo_params, timeout=10)
        geo_response.raise_for_status()
        geo_data = geo_response.json()

        if not geo_data.get("results"):
            return f"My apologies, I could not find a city named {city}. Please be more specific."

        location = geo_data["results"][0]
        latitude = location["latitude"]
        longitude = location["longitude"]
        city_name = location["name"]

        # Step 2: Weather Forecast - Get weather for the coordinates
        weather_url = "https://api.open-meteo.com/v1/forecast"
        weather_params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m"
        }
        weather_response = requests.get(weather_url, params=weather_params, timeout=10)
        weather_response.raise_for_status()
        weather_data = weather_response.json()

        # Step 3: Format the report
        current_weather = weather_data["current"]
        temp = current_weather["temperature_2m"]
        humidity = current_weather["relative_humidity_2m"]
        wind_speed = current_weather["wind_speed_10m"]
        weather_code = current_weather["weather_code"]
        
        weather_desc = WMO_CODES.get(weather_code, "an unknown weather condition")

        report = (
            f"As you command. Here is the weather report for {city_name}. "
            f"The sky is showing {weather_desc}. The current temperature is {temp:.1f} degrees Celsius, "
            f"with a humidity of {humidity} percent. The wind is blowing at {wind_speed:.1f} kilometers per hour."
        )
        return report

    except requests.exceptions.RequestException as e:
        return "I'm having trouble connecting to the weather service right now. Please check your internet data connection and try again in a moment."
    except (KeyError, IndexError):
        # This handles cases where the API response is valid but doesn't contain the expected data.
        return f"Sorry, I was unable to get the weather details for '{city_name}'. The data might be unavailable for that location."
    except Exception as e:
        print(f"An unexpected error occurred in get_weather: {e}")
        return "An unexpected error occurred while trying to get the weather."
