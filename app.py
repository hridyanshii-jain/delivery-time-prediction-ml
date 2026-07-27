from flask import Flask, render_template, request
import joblib
import pandas as pd
import pymysql

from dotenv import load_dotenv
import os

load_dotenv()

connection = pymysql.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)

cursor=connection.cursor()


app = Flask(__name__)

# Load saved model and encoders

model = joblib.load("models/delivery_time_model.pkl")
encoders = joblib.load("models/label_encoders.pkl")

print("✅ Model loaded successfully")
print(model)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
@app.route("/predict", methods=["POST"])
def predict():

    # Get values from HTML form
    distance = float(request.form["distance"])
    prep_time = float(request.form["prep_time"])

    weather = request.form["weather"]
    traffic = request.form["traffic"]
    vehicle = request.form["vehicle"]
    time = request.form["time"]
    
    


    # Encode copies for the model
    weather_encoded = encoders["Weather"].transform([weather])[0]
    traffic_encoded = encoders["Traffic_Level"].transform([traffic])[0]
    time_encoded = encoders["Time_of_Day"].transform([time])[0]
    vehicle_encoded = encoders["Vehicle_Type"].transform([vehicle])[0]

    input_data = pd.DataFrame({
        "Distance_km": [distance],
        "Weather": [weather_encoded],
        "Traffic_Level": [traffic_encoded],
        "Time_of_Day": [time_encoded],
        "Vehicle_Type": [vehicle_encoded],
        "Preparation_Time_min": [prep_time]
    })

    prediction = round(model.predict(input_data)[0])
  
  
    sql = """
INSERT INTO predictions
(
distance,
preparation_time,
weather,
traffic,
vehicle,
time_of_day,
predicted_delivery_time
)
VALUES (%s,%s,%s,%s,%s,%s,%s)
"""
    values = (
    distance,
    prep_time,
    weather,
    traffic,
    vehicle,
    time,
    prediction)
    cursor.execute(sql, values)
    connection.commit()

    print(input_data)
    print("Prediction:", prediction)

    return render_template(
        "result.html",
        prediction=prediction,
        distance=distance,
        prep_time=prep_time,
        weather=weather,
        traffic=traffic,
        vehicle=vehicle,
        time=time
    )
    
    
if __name__ == "__main__":
    app.run(debug=True)