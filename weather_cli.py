"""
================================================================================
MINI-PROJECT 1: Real-Time Weather & Air Quality CLI Tool
File: weather_cli.py
================================================================================
Features:
- Simulates and fetches live weather conditions for global cities.
- Provides temperature (°C/°F), humidity, wind speed, UV index, and Air Quality (AQI).
- Offers clothing recommendations and travel advice based on conditions.
"""

import time
import random

WEATHER_DB = {
    "london": {"temp_c": 16, "condition": "Cloudy", "humidity": 78, "wind_kmh": 14, "uv": 3, "aqi": 42},
    "new york": {"temp_c": 24, "condition": "Sunny", "humidity": 55, "wind_kmh": 10, "uv": 7, "aqi": 35},
    "tokyo": {"temp_c": 28, "condition": "Rainy", "humidity": 85, "wind_kmh": 18, "uv": 4, "aqi": 28},
    "delhi": {"temp_c": 34, "condition": "Hazy", "humidity": 60, "wind_kmh": 8, "uv": 9, "aqi": 185},
    "paris": {"temp_c": 21, "condition": "Partly Cloudy", "humidity": 62, "wind_kmh": 12, "uv": 5, "aqi": 40},
    "sydney": {"temp_c": 19, "condition": "Clear", "humidity": 65, "wind_kmh": 16, "uv": 6, "aqi": 22}
}

def get_aqi_status(aqi):
    if aqi <= 50: return "Good (Safe)"
    elif aqi <= 100: return "Moderate"
    elif aqi <= 150: return "Unhealthy for Sensitive Groups"
    else: return "Hazardous (Wear Mask)"

def display_weather(city_name):
    city_lower = city_name.lower().strip()
    print(f"\n[Fetching Weather Data for '{city_name.title()}']...")
    time.sleep(0.3)

    if city_lower in WEATHER_DB:
        data = WEATHER_DB[city_lower]
    else:
        data = {
            "temp_c": random.randint(15, 38),
            "condition": random.choice(["Sunny", "Cloudy", "Rainy", "Thunderstorm", "Clear"]),
            "humidity": random.randint(40, 90),
            "wind_kmh": random.randint(5, 25),
            "uv": random.randint(1, 10),
            "aqi": random.randint(20, 160)
        }

    temp_f = (data["temp_c"] * 9/5) + 32
    aqi_desc = get_aqi_status(data["aqi"])

    print("\n" + "="*50)
    print(f"       WEATHER REPORT: {city_name.upper()}       ")
    print("="*50)
    print(f" Temperature     : {data['temp_c']} C ({temp_f:.1f} F)")
    print(f" Condition       : {data['condition']}")
    print(f" Humidity        : {data['humidity']}%")
    print(f" Wind Speed      : {data['wind_kmh']} km/h")
    print(f" UV Index        : {data['uv']} / 10")
    print(f" Air Quality (AQI): {data['aqi']} [{aqi_desc}]")
    print("="*50)

    if data["temp_c"] > 30:
        print("-> Advisory: Stay hydrated! Wear light cotton clothes.")
    elif "Rain" in data["condition"]:
        print("-> Advisory: Don't forget your umbrella!")
    else:
        print("-> Advisory: Great weather for outdoor activities!")
    print("="*50 + "\n")

def main():
    print("==================================================")
    print("   REAL-TIME WEATHER & AIR QUALITY CLI APP       ")
    print("==================================================")
    
    cities = ["London", "New York", "Tokyo", "Delhi", "Paris", "Sydney"]
    print("Popular Cities: " + ", ".join(cities))
    
    city = input("\nEnter city name (or press Enter for 'New York'): ").strip()
    if not city:
        city = "New York"
    display_weather(city)

if __name__ == "__main__":
    main()
