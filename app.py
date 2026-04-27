from flask import Flask, jsonify
from flask_cors import CORS
from datetime import datetime

from utils import (
    predict_carbon,
    classify_carbon,
    get_green_windows,
    get_next_green_window,
    get_green_window_from_api,
    get_current_carbon_from_api   # ✅ add this
)

app = Flask(__name__)
CORS(app)

@app.route('/api/data')
def get_data():

    # 🔥 1. GET CURRENT CARBON (API → fallback ML)
    try:
        current_api_value = get_current_carbon_from_api()
    except Exception as e:
        print("Current API failed:", e)
        current_api_value = None

    # 🔥 2. GET GREEN WINDOW (API → fallback ML)
    try:
        api_window = get_green_window_from_api()

        if api_window and api_window != "API error":
            next_window = api_window
        else:
            raise Exception("API failed")

    except Exception as e:
        print("Green window API failed:", e)
        next_window = get_next_green_window()

    # 🔥 3. ML data (for full 24h view)
    green_hours = get_green_windows()
    current_hour = datetime.now().hour

    data = []

    for h in range(24):
        pred = predict_carbon(h)

        # 🔥 Hybrid logic for current hour
        if h == current_hour and current_api_value:
            carbon_value = current_api_value   # API (real-time)
        else:
            carbon_value = pred               # ML

        data.append({
            "hour": h,
            "carbon": round(carbon_value, 2),
            "category": classify_carbon(carbon_value)
        })

    return jsonify({
        "green_hours": green_hours,
        "next_window": next_window,
        "data": data
    })


if __name__ == '__main__':
    app.run(debug=True)