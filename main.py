import requests

from config import API_KEY

while True:
    print("=========================================")
    print("        🌤 WEATHER IN TERMINAL 🌤        ")
    print("=========================================")



    city = input("Enter the city name: ")
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric&lang=ua"
    response = requests.get(url)


    try:
        data = response.json()
        if response.status_code == 200:
            print(f"📍 City: {data['name']}")
            print(f"🌡 Temperature: {data['main']['temp']}°C")
            print(f"🌬 Feels like: {data['main']['feels_like']}°C")
            print(f"💧 Humidity: {data['main']['humidity']}%")
            print(f"💨 Wind speed: {data['wind']['speed']} m/s")
            print(f"☁️ Description: {data['weather'][0]['description']}")
            print("=========================================")
            break

        else:
            print(f"Error: {data['message']}")
            c = input("Enter the city name correctly: ")
            print("=========================================")

    except ValueError:
        print("Error: Failed to parse JSON response")
        print("=========================================")
        exit()

