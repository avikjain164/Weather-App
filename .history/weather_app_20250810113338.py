import requests
from datetime import datetime
import tkinter as tk
from tkinter import scrolledtext, messagebox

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

def get_weekly_forecast(lat, lon):
    url = f"https://api.openweathermap.org/data/2.5/onecall?lat={lat}&lon={lon}&exclude=minutely,hourly,alerts&units=metric&appid={API_KEY}"
    res = requests.get(url)
    if res.status_code == 200:
        return res.json()
    else:
        return None

def show_weather():
    cities_input = city_entry.get()
    if not cities_input:
        messagebox.showerror("Error", "Please enter at least one city name.")
        return
    
    cities = [city.strip() for city in cities_input.split(',')]
    output_box.delete(1.0, tk.END)  # Clear previous results

    for city in cities:
        output_box.insert(tk.END, f"\n{'=' * 50}\n")
        output_box.insert(tk.END, f"Weather Report for: {city}\n")
        output_box.insert(tk.END, f"{'=' * 50}\n")

        lat, lon, current_data = get_coordinates(city)

        if not lat or not lon:
            output_box.insert(tk.END, "City not found or error occurred.\n")
            continue

        temperature = current_data["main"]["temp"]
        feels_like = current_data["main"]["feels_like"]
        humidity = current_data["main"]["humidity"]
        pressure = current_data["main"]["pressure"]
        wind_speed = current_data["wind"]["speed"]
        description = current_data["weather"][0]["description"].capitalize()
        sunrise = format_time(current_data["sys"]["sunrise"])
        sunset = format_time(current_data["sys"]["sunset"])

        output_box.insert(tk.END, f"Current Temperature: {temperature}°C (Feels like {feels_like}°C)\n")
        output_box.insert(tk.END, f"Condition: {description}\n")
        output_box.insert(tk.END, f"Humidity: {humidity}%\n")
        output_box.insert(tk.END, f"Pressure: {pressure} hPa\n")
        output_box.insert(tk.END, f"Wind Speed: {wind_speed} m/s\n")
        output_box.insert(tk.END, f"Sunrise: {sunrise}\n")
        output_box.insert(tk.END, f"Sunset: {sunset}\n")

        output_box.insert(tk.END, "\n7-Day Forecast:\n")
        weekly_data = get_weekly_forecast(lat, lon)

        if weekly_data:
            for day in weekly_data["daily"]:
                date = datetime.fromtimestamp(day["dt"]).strftime('%A, %b %d')
                day_temp = day["temp"]["day"]
                night_temp = day["temp"]["night"]
                desc = day["weather"][0]["description"].capitalize()
                sunrise = format_time(day["sunrise"])
                sunset = format_time(day["sunset"])
                wind = day["wind_speed"]
                humidity = day["humidity"]

                output_box.insert(tk.END, f"\n{date}\n")
                output_box.insert(tk.END, f"Day: {day_temp}°C | Night: {night_temp}°C\n")
                output_box.insert(tk.END, f"Condition: {desc}\n")
                output_box.insert(tk.END, f"Humidity: {humidity}% | Wind: {wind} m/s\n")
                output_box.insert(tk.END, f"Sunrise: {sunrise} | Sunset: {sunset}\n")
        else:
            output_box.insert(tk.END, "Could not retrieve weekly forecast.\n")

# GUI setup
root = tk.Tk()
root.title("Weather App")
root.geometry("600x500")

tk.Label(root, text="Enter city names (comma-separated):").pack(pady=5)
city_entry = tk.Entry(root, width=50)
city_entry.pack()

tk.Button(root, text="Get Weather", command=show_weather).pack(pady=5)

output_box = scrolledtext.ScrolledText(root, wrap=tk.WORD, width=70, height=20)
output_box.pack(pady=5)

root.mainloop()
