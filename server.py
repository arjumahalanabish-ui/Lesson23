from flask import Flask, render_template, request
from weather import get_current_weather
from waitress import serve

app = Flask(__name__)

@app.route("/")
@app.route("/index")

def index():
    return render_template("index.html")

@app.route("/weather")
def weather():
    city = request.args.get("city")
    if not bool(city.strip()):
        city = "Gangtok"

    weather_data = get_current_weather(city)

    # check if the API returned a valid response
    if weather_data.get("cod") != 200:
        return render_template("city-not-found.html")
    
    return render_template("weather.html", 
                           title=weather_data["name"],
                           status=weather_data["weather"][0]["description"],
                           temp=f"{weather_data["main"]["temp"]:.1f}°C",
                           feels_like=f"{weather_data["main"]["feels_like"]:.1f}°C",
                           humidity=f"{weather_data["main"]["humidity"]}%" 
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)