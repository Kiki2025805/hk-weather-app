from flask import Flask, render_template
import requests

app = Flask(__name__)

def get_hk_weather():
    url = "https://data.weather.gov.hk/weatherAPI/opendata/weather.php?dataType=rhrread&lang=en"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()

    temperature = data["temperature"]["data"][1]["value"]
    humidity = data["humidity"]["data"][0]["value"]
    update_time = data["updateTime"]
    icon = data["icon"][0]

    return {
        "temperature": temperature,
        "humidity": humidity,
        "update_time": update_time,
        "icon": icon
    }

@app.route("/")
def home():
    try:
        weather = get_hk_weather()
        return render_template("index.html", weather=weather)
    except Exception:
        return "Error: unable to load weather data."

if __name__ == "__main__":
    app.run(debug=True)