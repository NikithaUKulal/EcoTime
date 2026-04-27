import pickle
import pandas as pd   # ✅ CORRECT
import numpy as np
import requests

# 🔐 PUT YOUR REAL API KEY HERE
API_KEY = "wdKjReuPwvSGue2bQCD8"

# ---------------- API FUNCTIONS ---------------- #

def get_api_forecast():
    url = "https://api.electricitymaps.com/v3/carbon-intensity/forecast"

    headers = {
        "auth-token": API_KEY
    }

    params = {
        "zone": "IN-SO"
    }

    response = requests.get(url, headers=headers, params=params)

    if response.status_code != 200:
        print("API Error:", response.text)
        return None

    return response.json()["forecast"]


def get_current_carbon_from_api():
    forecast = get_api_forecast()

    if not forecast:
        return None

    return forecast[0]["carbonIntensity"]


def get_green_window_from_api():
    forecast = get_api_forecast()

    if not forecast:
        return "API error"

    values = [item["carbonIntensity"] for item in forecast]

    avg = sum(values) / len(values)

    green_hours = []

    for item in forecast:
        hour = int(item["datetime"][11:13])

        if item["carbonIntensity"] < avg:
            green_hours.append(hour)

    if not green_hours:
        return "No green window found"

    start = green_hours[0]
    end = start

    for i in range(1, len(green_hours)):
        if green_hours[i] == green_hours[i-1] + 1:
            end = green_hours[i]
        else:
            break

    return f"{start}:00 - {end}:00"


# ---------------- ML MODEL ---------------- #

model = pickle.load(open('model/model.pkl', 'rb'))


def predict_carbon(hour):
    df = pd.DataFrame([[hour]], columns=['hour'])  # ✅ FIXED
    return model.predict(df)[0]


# ---------------- LOGIC ---------------- #

def classify_carbon(value):
    if value < 380:
        return "Low (Green)"
    elif value < 450:
        return "Medium"
    else:
        return "High"


def get_green_windows():
    results = []
    for h in range(24):
        pred = predict_carbon(h)

        if pred < 380:
            results.append(h)

    return results


def get_next_green_window():
    green_hours = get_green_windows()

    if not green_hours:
        return "No green window found"

    start = green_hours[0]
    end = start

    for i in range(1, len(green_hours)):
        if green_hours[i] == green_hours[i-1] + 1:
            end = green_hours[i]
        else:
            break

    return f"{start}:00 - {end}:00"