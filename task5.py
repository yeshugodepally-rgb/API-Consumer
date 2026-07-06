import requests
import json

# Dictionary of some cities with latitude and longitude
cities = {
    "delhi": (28.6139, 77.2090),
    "mumbai": (19.0760, 72.8777),
    "kolkata": (22.5726, 88.3639),
    "chennai": (13.0827, 80.2707),
    "hyderabad": (17.3850, 78.4867),
    "bangalore": (12.9716, 77.5946),
    "pune": (18.5204, 73.8567)
}

city = input("Enter city name: ").lower()

if city not in cities:
    print("Sorry! City not available.")
else:
    latitude, longitude = cities[city]

    url = (
        f"https://api.open-meteo.com/v1/forecast?"
        f"latitude={latitude}&longitude={longitude}&current_weather=true"
    )

    try:
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()

            weather = data["current_weather"]

            print("\n------ Weather Report ------")
            print("City:", city.title())
            print("Temperature:", weather["temperature"], "°C")
            print("Wind Speed:", weather["windspeed"], "km/h")
            print("Wind Direction:", weather["winddirection"], "°")
            print("Weather Code:", weather["weathercode"])
            print("Time:", weather["time"])

            # Save JSON data into a file
            with open("weather_data.json", "w") as file:
                json.dump(data, file, indent=4)

            print("\nWeather data saved to weather_data.json")

        else:
            print("Failed to fetch weather data.")

    except requests.exceptions.RequestException as e:
        print("Error:", e)
