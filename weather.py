import requests
from dotenv import load_dotenv
import os
from pprint import pprint

load_dotenv()

def get_current_weather(city="Gangtok"):
    request_url = f"https://api.openweathermap.org/data/2.5/weather?appid={os.getenv('API_key')}&q={city}&units=metric"

    weather_data = requests.get(request_url).json()
    return weather_data 

if __name__ == "__main__":
    print("\n*** Get Current Weather ***\n")
    city = input("Enter the city name: ")

    # check if the user entered a valid city name or only a string with spaces
    if not bool(city.strip()):
        city = "Gangtok"

    weather_data = get_current_weather(city)
    print("\n")
    pprint(weather_data)
