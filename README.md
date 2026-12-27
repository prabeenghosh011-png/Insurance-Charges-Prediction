# 🏥 Insurance Price Prediction

A Machine Learning web application that estimates medical insurance charges from a person's details. It has an HTML, CSS and JavaScript frontend and a Python Flask backend.

## 🚀 Project Overview

A Linear Regression model is trained on an insurance dataset. The user fills in a form, the frontend sends the details to the Flask API, and the backend returns the estimated charges.

## ✨ Features

- Separate frontend and backend
- Simple form that works on desktop and mobile
- Input checks on the server
- Same data preprocessing as the Jupyter Notebook
- Instant price estimate

## 🛠️ Technologies Used

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python, Flask
- **Machine Learning:** Pandas, Scikit-learn, Joblib
- **Analysis:** Jupyter Notebook, NumPy, Matplotlib, Seaborn, SciPy

## 📂 Project Structure

```text
├── README.md
├── requirements.txt
├── backend/
│   ├── app.py
│   ├── train_model.py
│   ├── insurance.csv
│   └── insurance_price_prediction.ipynb
└── frontend/
    ├── index.html
    ├── style.css
    └── script.js
```

## ⚙️ Installation & Setup

**1. Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**2. Open the project folder**

```bash
cd YOUR_REPOSITORY_NAME
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Train the model and start the server**

```bash
cd backend
python train_model.py
python app.py
```

**5. Open the app** at http://127.0.0.1:5000

To run the notebook as well, install its extra libraries:

```bash
pip install notebook numpy matplotlib seaborn scipy
```

## 🔌 API

`POST /predict`

```json
{"age": 30, "sex": "male", "bmi": 25, "children": 0, "smoker": "no", "region": "northeast"}
```

The response contains the estimate, in the form `{"charges": <number>}`.

## 📊 Dataset

`insurance.csv` contains age, sex, BMI, children, smoker, region and charges. The model uses age, sex, BMI, children, smoking, whether the region is southeast, and whether BMI is 30 or more.

## 🎯 Objective

To understand which factors affect medical insurance costs and turn the model into a working web application.

> This is a student project. Its estimates are not real insurance quotes.
