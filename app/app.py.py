from flask import Flask, render_template, request
import pickle
import pandas as pd
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

model = pickle.load(
    open(os.path.join(BASE_DIR, "models", "xgboost_model.pkl"), "rb")
)

scaler = pickle.load(
    open(os.path.join(BASE_DIR, "models", "minmax_scaler.pkl"), "rb")
)

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():

    SeniorCitizen = int(request.form['SeniorCitizen'])
    Partner = int(request.form['Partner'])
    Dependents = int(request.form['Dependents'])
    tenure = float(request.form['tenure'])

    OnlineSecurity = int(request.form['OnlineSecurity'])
    OnlineBackup = int(request.form['OnlineBackup'])
    DeviceProtection = int(request.form['DeviceProtection'])
    TechSupport = int(request.form['TechSupport'])

    Contract = int(request.form['Contract'])
    PaperlessBilling = int(request.form['PaperlessBilling'])
    PaymentMethod = int(request.form['PaymentMethod'])

    MonthlyCharges = float(request.form['MonthlyCharges'])
    TotalCharges = float(request.form['TotalCharges'])

    data = pd.DataFrame([[

        SeniorCitizen,
        Partner,
        Dependents,
        tenure,
        OnlineSecurity,
        OnlineBackup,
        DeviceProtection,
        TechSupport,
        Contract,
        PaperlessBilling,
        PaymentMethod,
        MonthlyCharges,
        TotalCharges

    ]], columns=[

        'SeniorCitizen',
        'Partner',
        'Dependents',
        'tenure',
        'OnlineSecurity',
        'OnlineBackup',
        'DeviceProtection',
        'TechSupport',
        'Contract',
        'PaperlessBilling',
        'PaymentMethod',
        'MonthlyCharges',
        'TotalCharges'

    ])

    # Scaling
    scale_cols = ['tenure', 'MonthlyCharges', 'TotalCharges']
    data[scale_cols] = scaler.transform(data[scale_cols])

    prediction = model.predict(data)[0]

    if prediction == 1:
        result = "Customer is likely to Churn"
    else:
        result = "Customer is likely to Stay"

    return render_template('index.html', prediction=result)


if __name__ == "__main__":
    app.run(debug=True)