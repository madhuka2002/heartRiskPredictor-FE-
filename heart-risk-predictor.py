from flask import Flask, render_template, request
import joblib
import numpy as np

model = joblib.load('heart_risk_regression.sav')
model_poly = joblib.load('model_poly.sav')
model_qntl_data = joblib.load('model_qntl_data.sav')
model_qntl_target = joblib.load('model_qntl_target.sav')

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('patient_details.html')

@app.route('/getresults', methods=['POST'])
def getresults():

    result = request.form

    name = result['name']
    gender = int(result['gender']) - 1  # Convert 1/2 to 0/1
    age = float(result['age'])
    tc = float(result['tc'])
    hdl = float(result['hdl'])
    sbp = float(result['sbp'])
    smoke = int(result['smoke'])  # Already 0/1
    diab = int(result['diab'])  # Already 0/1

    # Model was trained with 7 features; omit blood pressure medication to match training schema
    test_data = np.array([gender, age, tc, hdl, sbp, smoke, diab]).reshape(1, -1)
    
    test_data = model_qntl_data.transform(test_data)
    test_data = model_poly.transform(test_data)

    prediction = model.predict(test_data)

    prediction = model_qntl_target.inverse_transform(prediction.reshape(-1, 1))


    resultDict = {
        'name': name,
        'risk': round(float(prediction[0][0]), 2)
    }

    return render_template('patient_results.html', result=resultDict)

app.run(debug=True)

