from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)

# Load the model
model = joblib.load('knn_model.pkl')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Extract input from form
        features = [
            float(request.form.get('battery_power')),
            int(request.form.get('blue')),
            float(request.form.get('clock_speed')),
            int(request.form.get('dual_sim')),
            int(request.form.get('fc')),
            int(request.form.get('four_g')),
            int(request.form.get('int_memory')),
            float(request.form.get('m_dep')),
            int(request.form.get('mobile_wt')),
            int(request.form.get('n_cores')),
            int(request.form.get('pc')),
            int(request.form.get('px_height')),
            int(request.form.get('px_width')),
            int(request.form.get('ram')),
            int(request.form.get('sc_h')),
            int(request.form.get('sc_w')),
            int(request.form.get('talk_time')),
            int(request.form.get('three_g')),
            int(request.form.get('touch_screen')),
            int(request.form.get('wifi'))
        ]

        prediction = model.predict([features])[0]
        price_ranges = ['Low', 'Medium', 'High', 'Very High']
        result = f"Predicted Price Range: {price_ranges[prediction]}"
        return render_template('index.html', result=result)

    except Exception as e:
        return render_template('index.html', result=f"Error: {str(e)}")

if __name__ == '__main__':
    app.run(debug=True)
