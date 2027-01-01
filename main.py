import requests
import os
from dotenv import load_dotenv

API_KEY = "YOUR_NEW_API_KEY"

load_dotenv()

API_KEY = os.getenv("API_KEY")

# Get city name from user
def get_city():
    while True:
        city = input("🌍 Enter city name: ").strip()

        if city:
            return city

        print("City name cannot be blank!")


# Fetch current weather and 3-day forecast data
def fetch_weather(city):
    current_url = f"https://api.weatherapi.com/v1/current.json?key={API_KEY}&q={city}&aqi=no"
    forecast_url = f"https://api.weatherapi.com/v1/forecast.json?key={API_KEY}&q={city}&days=3&aqi=no"

    print("\n📡 Fetching data from API...")

    current_data = requests.get(current_url, timeout=10).json()
    forecast_data = requests.get(forecast_url, timeout=10).json()

    # Check for API errors
    if "error" in current_data or "error" in forecast_data:
        print("❌ Invalid city name or API key.")
        return None, None

    print("✅ Data fetched successfully!\n")
    return current_data, forecast_data


# Display current weather details
def show_current_weather(data):
    loc = data["location"]
    cur = data["current"]

    city_name = loc["name"]
    country = loc["country"]

    temp_c = cur["temp_c"]
    feels_like = cur["feelslike_c"]
    humidity = cur["humidity"]
    wind_kph = cur["wind_kph"]
    condition = cur["condition"]["text"]
    uv_index = cur["uv"]

    print("=" * 40)
    print(f"📍 {city_name.upper()}, {country}")
    print("=" * 40)
    print(f"🌡️ Temperature : {temp_c}°C (Feels like {feels_like}°C)")
    print(f"💧 Humidity : {humidity}%")
    print(f"💨 Wind Speed : {wind_kph} kph")
    print(f"☁️ Condition : {condition}")
    print(f"☀️ UV Index : {uv_index}")

    # Display weather alerts
    if uv_index >= 8:
        print("⚠️ UV Alert: Apply sunscreen!")

    if humidity >= 70:
        print("⚠️ Humidity Alert: Very humid today!")

    if wind_kph >= 40:
        print("⚠️ Wind Alert: Strong winds!")


# Display 3-day weather forecast
def show_forecast(forecast_data):
    days = forecast_data["forecast"]["forecastday"]

    print("\n📅 3-Day Forecast:")
    print("-" * 40)

    temps = []
    conditions = set()

    # Loop through each forecast day
    for day in days:
        date = day["date"]
        max_temp = day["day"]["maxtemp_c"]
        min_temp = day["day"]["mintemp_c"]
        avg_temp = day["day"]["avgtemp_c"]
        condition = day["day"]["condition"]["text"]
        rain_pct = day["day"]["daily_chance_of_rain"]

        temps.append(max_temp)
        conditions.add(condition)

        # Check weather conditions and set alerts
        if max_temp >= 40:
            alert = "🔴 Very Hot"
        elif max_temp >= 35:
            alert = "🟡 Hot Day"
        elif rain_pct >= 70:
            alert = "🌧️ High Rain Chance"
        else:
            alert = "✅ Normal"

        print(f"\n📆 {date}")
        print(f"Max: {max_temp}°C | Min: {min_temp}°C | Avg: {avg_temp}°C")
        print(f"Condition: {condition} | Rain Chance: {rain_pct}%")
        print(f"Alert: {alert}")

    return temps, conditions


# Main function to run the project
def main():
    city = get_city()

    current_data, forecast_data = fetch_weather(city)

    if not current_data or not forecast_data:
        print("Could not fetch data. Exiting.")
        return

    show_current_weather(current_data)

    temps, conditions = show_forecast(forecast_data)


# Run the program
if __name__ == "__main__":
    main()