from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "6686e5b2ae124e95a92125134260705"

@app.route("/", methods=["GET", "POST"])
def home():

    weather = None

    if request.method == "POST":

        city = request.form["city"]

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

        response = requests.get(url)

        data = response.json()

        print(data)

        if response.status_code == 200:

            weather = {
                "city": data["name"],
                "temp": data["main"]["temp"],
                "desc": data["weather"][0]["description"]
            }

        else:
            weather = {
                "error": data.get("message", "City not found")
            }

    return render_template("index.html", weather=weather)

if __name__ == "__main__":
    app.run(debug=True)