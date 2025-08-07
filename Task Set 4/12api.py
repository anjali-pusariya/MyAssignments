import requests

def get_weather(city):

# ==============Gets current weather details for a city using OpenWeatherMap API.===============
    
    api_key = "c18bd257dbfc1cc24827460c885695f5"  # replace with your real API key
    base_url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        'q': city,
        'appid': api_key,
        'units': 'metric'  # use 'imperial' for Fahrenheit
    }

# Make a GET request to the weather API

    response = requests.get(base_url, params=params)
    data = response.json()

    if response.status_code == 200:
        print(f"\nWeather in {city}:")
        print(f"Temperature: {data['main']['temp']}°C")
        print(f"Humidity: {data['main']['humidity']}%")
        print(f"Description: {data['weather'][0]['description']}")
    else:
        print("City not found or error in API request.")

city = input("Enter city name: ")
get_weather(city)



# ========= Sample Test Cases ===========

print("\n===================Running test cases...==================\n")

# List of cities to test
test_cities = ["bhilai", "durg", "raipur", "InvalidCity123"]

for city in test_cities:
    print(f"\nTesting city: {city}")
    get_weather(city)
