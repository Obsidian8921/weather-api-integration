
import requests

try:
    city = input("Enter city name: ").strip()

    if not city:
        print("Please enter a city name.")

    else:
        # Get city coordinates
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"

        geo_params = {
    "name": city,
    "count": 10,
    "language": "en",
    "format": "json"
}

        geo_response = requests.get(
            geo_url, params=geo_params, timeout=10
        )
        geo_response.raise_for_status()

        location = geo_response.json()

        if not location.get("results"):
            print("City not found.")

        else:
            places = location["results"]

            place = next(
                (p for p in places if p.get("country_code") == "IN"),
                places[0]
            )

            latitude = place["latitude"]
            longitude = place["longitude"]
            city_name = city.title()
            state = place.get("admin1", "")
            country = place.get("country", "")

            # Get weather information
            weather_url = "https://api.open-meteo.com/v1/forecast"

            weather_params = {
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m,relative_humidity_2m,apparent_temperature,wind_speed_10m"
            }

            response = requests.get(
                weather_url, params=weather_params, timeout=10
            )
            response.raise_for_status()

            data = response.json()
            current = data["current"]

            # Extract weather details
            temperature = current["temperature_2m"]
            humidity = current["relative_humidity_2m"]
            feels_like = current["apparent_temperature"]
            wind_speed = current["wind_speed_10m"]

            # Display results
            print("\n" + "=" * 35)
            print("        WEATHER INFORMATION")
            print("=" * 35)
            print(f"Location      : {city_name}, {state}, {country}")
            print(f"Temperature   : {temperature} °C")
            print(f"Humidity      : {humidity}%")
            print(f"Feels Like    : {feels_like} °C")
            print(f"Wind Speed    : {wind_speed} km/h")
            print("=" * 35)

except requests.exceptions.Timeout:
    print("Request timed out. Please try again.")

except requests.exceptions.ConnectionError:
    print("Connection error. Check your internet connection.")

except requests.exceptions.RequestException as e:
    print("API request failed:", e)

except (KeyError, ValueError, IndexError):
    print("Unable to process the weather data.")
