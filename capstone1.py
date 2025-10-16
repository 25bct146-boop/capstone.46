import requests
def get_weather(city):
    api_key = "YOUR_API_KEY"  # replace with your OpenWeatherMap API key
    base_url = "http://api.openweathermap.org/data/2.5/weather?"

    # create complete URL
    complete_url = f"{base_url}appid={api_key}&q={city}&units=metric"

    # get response
    response = requests.get(complete_url)
    data = response.json()

    if data["cod"] != "404":
        main = data["main"]
        weather = data["weather"][0]

        print(f"\nWeather Report for {city.capitalize()}:")
        print(f"Temperature: {main['temp']}°C")
        print(f"Humidity: {main['humidity']}%")
        print(f"Pressure: {main['pressure']} hPa")
        print(f"Description: {weather['description'].capitalize()}")
    else:
        print("City not found. Please check the name again.")

# main program
city_name = input("Enter city name: ")
get_weather(city_name)
