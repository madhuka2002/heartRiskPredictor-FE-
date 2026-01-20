from flask import Flask, render_template, request
import joblib
import numpy as np

model = joblib.load('heartRiskRegModel.sav')
app = Flask(__name__)

@app.route('/')
def index():
    return render_template('patient_details.html')

@app.route('/getresults', methods=['POST'])
def getresults():
    result = request.form

    name = result['name']
    gender = float(result['gender'])
    age = float(result['age'])
    tc = float(result['tc'])
    hdl = float(result['hdl'])
    sbp = float(result['sbp'])
    smoke = float(result['smoke'])
    diab = float(result['diab'])

    # Model was trained with 7 features; omit blood pressure medication to match training schema
    test_data = np.array([gender, age, tc, hdl, sbp, smoke, diab]).reshape(1, -1)
    prediction = model.predict(test_data)
    
    resultDict = {
        'name': name,
        'risk': round(float(prediction[0]), 2)
    }

    return render_template('patient_results.html', result=resultDict)

app.run(debug=True)

