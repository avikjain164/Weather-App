import requests

def get_weather(city, api_key):
    base_url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }
    response = requests.get(base_url, params=params)
    
    if response.status_code == 200:
        data = response.json()
        weather = {
            "city": data["name"],
            "temperature": data["main"]["temp"],
            "description": data["weather"][0]["description"],
            "humidity": data["main"]["humidity"],
            "wind_speed": data["wind"]["speed"]
        }
        return weather
    else:
        return None

def display_weather(weather):
    print(f"\nWeather in {weather['city']}:")
    print(f"🌡️ Temperature: {weather['temperature']}°C")
    print(f"☁️ Description: {weather['description'].title()}")
    print(f"💧 Humidity: {weather['humidity']}%")
    print(f"💨 Wind Speed: {weather['wind_speed']} m/s")

def main():
    api_key = "YOUR_API_KEY_HERE"  # 🔁 Replace with your real API key!
    city = input("Enter city name: ")
    weather = get_weather(city, api_key)
    
    if weather:
        display_weather(weather)
    else:
        print("❌ Could not retrieve weather data. Please check the city name.")

if __name__ == "__main__":
    main()
