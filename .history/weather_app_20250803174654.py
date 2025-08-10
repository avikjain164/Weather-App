import requests  

api_key = "67c5c6037f6f3dbfe963fdf18259023a"


city = input("Enter the cities name: ")

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

response = requests.get(url)

data = response.json()

if response.status_code == 200:
    temperature = data["main"]["temp"]  
    description = data["weather"][0]["description"]  

    print(f"Weather in {city}:")
    print(f"Temperature: {temperature}°C")
    print(f"Description: {description}")

else:
    print(" City not found or there was an error.")
