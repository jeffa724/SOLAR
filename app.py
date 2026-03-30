import pickle
import pandas as pd
from flask import Flask, request, jsonify

app = Flask(__name__)

# Load the saved model
model = pickle.load(open('model.pkl', 'rb'))

@app.route('/')
def home():
    return "Solar Model API is running!"

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json  # expects JSON input

    df = pd.DataFrame([{
        'temperature_c':    data['temperature_c'],
        'sunlight_hours':   data['sunlight_hours'],
        'cloud_cover_pct':  data['cloud_cover_pct'],
        'panel_age_years':  data['panel_age_years'],
        'panel_type_code':  data['panel_type_code'],
        'location_code':    data['location_code'],
        'month':            data['month']
    }])

    prediction = model.predict(df)[0]
    return jsonify({'predicted_kwh': round(float(prediction), 2)})

if __name__ == '__main__':
    app.run(debug=True)