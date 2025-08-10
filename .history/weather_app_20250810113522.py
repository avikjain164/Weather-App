import requests
from datetime import datetime
import tkinter as tk
from tkinter import messagebox

API_KEY = "67c5c6037f6f3dbfe963fdf18259023a"

def format_time(timestamp):
    return datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d %H:%M:%S')

def get_coordinates(city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    res = requests.get(url)
    if res.status_code == 200:
        data = res.json()
        lat = data["coord"]["lat"]
        lon = data["coord"]["lon"]
        return lat, lon, data
    else:
        return None, None, None

def show_weather():
    city = city_entry.get().strip()
    if not city:
        messagebox.showerror("Error", "Please enter a city name.")
        return

    lat, lon, current_data = get_coordinates(city)

    if not lat or not lon:
        messagebox.showerror("Error", "City not found or error occurred.")
        return

    # Extract current weather details
    temperature = current_data["main"]["temp"]
    feels_like = current_data["main"]["feels_like"]
    humidity = current_data["main"]["humidity"]
    pressure = current_data["main"]["pressure"]
    wind_speed = current_data["wind"]["speed"]
    description = current_data["weather"][0]["description"].capitalize()
    sunrise = format_time(current_data["sys"]["sunrise"])
    sunset = format_time(current_data["sys"]["sunset"])

    # Update labels
    result_label.config(
        text=(
            f"Temperature: {temperature}°C (Feels like {feels_like}°C)\n"
            f"Condition: {description}\n"
            f"Humidity: {humidity}%\n"
            f"Pressure: {pressure} hPa\n"
            f"Wind Speed: {wind_speed} m/s\n"
            f"Sunrise: {sunrise}\n"
            f"Sunset: {sunset}"
        )
    )

# GUI setup
root = tk.Tk()
root.title("Weather App")
root.geometry("500x300")

tk.Label(root, text="Enter City Name:").pack(pady=5)
city_entry = tk.Entry(root, width=40)
city_entry.pack()

tk.Button(root, text="Get Weather", command=show_weather).pack(pady=10)

result_label = tk.Label(root, text="", justify="left", font=("Arial", 10))
result_label.pack(pady=10)

root.mainloop()
