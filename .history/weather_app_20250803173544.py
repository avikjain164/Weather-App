import requests  # lets us get data from the internet

# Replace YOUR_API_KEY_HERE with your actual OpenWeatherMap API key:
api_key = 67c5c6037f6f3dbfe963fdf18259023a

# Ask the user to type a city name
city = input("Enter a city name: ")

# URL to get the weather data for the city in metric units (Celsius)
url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

# Send a request to the website and get the response
response = requests.get(url)

# Convert the response to JSON (dictionary)
data = response.json()

# If the request was successful, print weather info
if response.status_code == 200:
    temperature = data["main"]["temp"]  # current temperature
    description = data["weather"][0]["description"]  # weather description

    print(f"Weather in {city}:")
    print(f"Temperature: {temperature}°C")
    print(f"Description: {description}")

# If city is not found or error, show this message
else:
    print("❌ City not found or there was an error.")
