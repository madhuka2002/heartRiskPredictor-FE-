# Heart Risk Prediction Model

This repository contains a **machine learning–based regression model** for predicting **cardiovascular disease risk** using patient health metrics.  
The model is built using **supervised learning**, advanced **feature engineering**, and achieves a strong predictive performance with an **R² score of 0.88**.

> ✅ This repository includes **machine learning model**, **preprocessing logic**, and a **Flask web application** for interactive predictions.

---

## 🧠 Project Overview

The **Heart Risk Prediction Model** analyzes key patient health indicators and outputs a **numerical risk score** representing the likelihood of cardiovascular disease.

The project emphasizes:
- Correct **data preprocessing**
- Proper **feature engineering order**
- Model **reproducibility**
- High predictive performance

---

## 📊 Model Information

- **Learning Type**: Supervised Learning
- **Model Type**: Regression Model
- **Performance Metric**:
  - **R² Score**: **0.88**
- **Model Serialization**: `joblib`

---

## 🔧 Feature Engineering Pipeline (Mandatory Order)

To reproduce results or retrain the model correctly, **all preprocessing steps must be applied in the exact order below**.

> ❗ Changing the order will lead to incorrect predictions and degraded performance.

### ✅ Step 1: Outlier Handling
- Detects and treats extreme values in numerical features.
- Prevents distortion during scaling and polynomial expansion.

---

### ✅ Step 2: Label Encoding
- Converts categorical variables into numerical form.
- Applied to:
  - Gender
  - Smoking status
  - Diabetes status
- Required before numerical transformations.

---

### ✅ Step 3: Feature Scaling (QuantileTransformer)
- Normalizes feature distributions.
- Reduces skewness and stabilizes feature ranges.
- Improves robustness against remaining outliers.

---

### ✅ Step 4: Polynomial Feature Generation
- Generates interaction and higher-order terms using `PolynomialFeatures`.
- Captures non-linear relationships between health indicators.
- Applied **after scaling** to prevent feature explosion.

---

### 🔁 Final Preprocessing Flow

```

Outlier Handling
↓
Label Encoding
↓
QuantileTransformer
↓
PolynomialFeatures
↓
Regression Model

```

---

## 📥 Input Features

The model uses **7 health-related features**:

1. **Gender** – Label encoded
2. **Age** – Years
3. **Total Cholesterol (TC)** – mg/dL
4. **HDL Cholesterol** – mg/dL
5. **Systolic Blood Pressure (SBP)** – mmHg
6. **Smoking Status** – Encoded (Yes / No)
7. **Diabetes Status** – Encoded (Yes / No)

---

## 📤 Output

- **Risk Score** (numerical value)
- Higher values indicate **higher cardiovascular disease risk**

---

## 📂 Project Structure

```

heart-risk-predictor/
├── heartRiskRegModel.sav     # Trained regression model
├── cardio_dataset.csv       # Dataset reference
├── model_training.ipynb     # Training & evaluation notebook
└── README.md

````

---

## ▶️ How to Use the Model

### Load the Model
```python
import joblib

model = joblib.load("heartRiskRegModel.sav")
````

### Make a Prediction

> ⚠️ Input data must already be processed using the **same preprocessing pipeline**.

```python
import numpy as np

sample_input = np.array([[1, 55, 220, 45, 140, 1, 0]])
prediction = model.predict(sample_input)

print("Predicted Risk Score:", prediction[0])
```

---

## 🧪 Re-Training the Model

To retrain the model correctly:

1. Load the dataset
2. Apply preprocessing in the **mandatory order**
3. Train the regression model
4. Evaluate using R² score
5. Save the trained model using `joblib`

> 💡 Best practice: Use `sklearn.pipeline.Pipeline` to avoid mistakes.

---

## 🛠️ Technologies Used

* Python
* NumPy
* Scikit-learn
* joblib

---

## 📌 Notes

* The output is a **statistical prediction**, not a medical diagnosis.
* Model accuracy depends on data quality and preprocessing consistency.
* Always reuse the same fitted transformers during prediction.

---

## ⚠️ Disclaimer

This project is developed **for educational and research purposes only**.
It must **not** be used as a replacement for professional medical advice or diagnosis.

---

## 🌐 Flask Web Application

A Flask web application is included for interactive cardiovascular risk predictions.

### Features:
- **Home Page** (`/`) – Welcome interface
- **Page 1** (`/page1`) – Information page
- **Patient Prediction Page** (`/page2`) – Interactive form for entering patient health metrics and receiving risk predictions

### Templates:
- `patient_details.html` – Patient information input form
- `patient_results.html` – Results display page
- `test01.html` – Test template

### Running the Flask App:
```bash
python flask001.py
```
The app will start on `http://localhost:5000/` in debug mode.

---

## 📦 Project Files

| File | Purpose |
|------|---------|
| `heart-risk-predictor.py` | Main ML model and preprocessing pipeline |
| `flask001.py` | Flask web application |
| `cardio_dataset.csv` | Processed dataset |
| `cardio_dataset-original.csv` | Original unprocessed dataset |
| `heart_risk_regression.sav` | Trained regression model (serialized) |
| `heartRiskRegModel.sav` | Alternative model serialization |
| `model_poly.sav` | Polynomial feature model |
| `model_qntl_data.sav` | QuantileTransformer for features |
| `model_qntl_target.sav` | QuantileTransformer for target variable |
| `requirements.txt` | Python dependencies |
| `templates/` | HTML templates for Flask app |

---

## 📋 Requirements

Install dependencies using:
```bash
pip install -r requirements.txt
```

**Required Packages:**
- `flask` – Web framework
- `numpy` – Numerical computing
- `scikit-learn` – Machine learning library
- `joblib` – Model serialization

---

## ✍️ Author

**Madhuka Malshan**
Software Engineering Student
National Institute of Business Management (NIBM), Sri Lanka


