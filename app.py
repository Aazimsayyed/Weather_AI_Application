from flask import Flask, request, jsonify
from flask_cors import CORS
import random
from datetime import datetime

app = Flask(__name__)
CORS(app)  # allow frontend (HTML/JS) to talk to this backend

# ✅ AI Logic Function
def generate_ai_advice(weather, aqi):
    advice_list = []

    # Weather-based advice
    if "rain" in weather.lower():
        advice_list.append("🌧 Don’t forget your umbrella today!")
    elif "clear" in weather.lower():
        advice_list.append("☀️ Great day for a walk outside.")
    elif "cloud" in weather.lower():
        advice_list.append("☁️ A bit cloudy — maybe carry a light jacket.")
    elif "snow" in weather.lower():
        advice_list.append("❄️ Dress warmly, it’s snowy out there!")
    else:
        advice_list.append("🌤 Stay prepared, weather can change quickly.")

    # AQI-based advice
    if aqi == 1:
        advice_list.append("🌱 Air quality is excellent, enjoy the outdoors!")
    elif aqi == 2:
        advice_list.append("🙂 Air quality is fair, safe to be outside.")
    elif aqi == 3:
        advice_list.append("😷 Air quality is moderate, limit long outdoor activities.")
    elif aqi == 4:
        advice_list.append("⚠️ Poor air quality — consider wearing a mask outdoors.")
    elif aqi == 5:
        advice_list.append("🚫 Very unhealthy! Stay indoors if possible.")
    else:
        advice_list.append("ℹ️ AQI data not available, stay cautious.")

    # Fun random tip
    fun_facts = [
        "💡 Fun fact: Clouds can weigh over a million pounds!",
        "💡 Did you know? The highest temperature ever recorded was 56.7°C in Death Valley.",
        "💡 Weather changes can boost your mood — go get some sunlight if it’s clear!",
        "💡 Drinking water keeps you healthy in all weather conditions.",
        "💡 The smell of rain is called 'petrichor'."
    ]
    advice_list.append(random.choice(fun_facts))

    # Add date + day info
    today = datetime.now()
    advice_list.append(f"📅 Today is {today.strftime('%A, %d %B %Y')}")

    return " | ".join(advice_list)


# ✅ API Endpoint
@app.route('/ai-insights', methods=['POST'])
def ai_insights():
    try:
        data = request.get_json()
        weather = data.get("weather", "Unknown")
        aqi = data.get("aqi", 0)

        advice = generate_ai_advice(weather, aqi)
        return jsonify({"advice": advice})

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ✅ Run Server
if __name__ == '__main__':
    app.run(debug=True)
