# 📊 Telecom Customer Churn Prediction

## 📌 Project Overview

Customer churn is one of the biggest challenges faced by telecom companies. This project uses Machine Learning to predict whether a customer is likely to leave the telecom service based on customer demographics, service usage, contract details, and billing information.

The model is trained on the IBM Telco Customer Churn Dataset and deployed using Flask, providing a user-friendly web interface for real-time churn prediction.

---

## 🎯 Objective

The primary objective of this project is to:

* Identify customers who are likely to churn.
* Help telecom companies improve customer retention strategies.
* Enable data-driven decision-making through predictive analytics.

---

## 🛠 Technologies Used

### Programming Language

* Python

### Libraries

* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-Learn
* XGBoost
* Imbalanced-Learn (SMOTE)

### Deployment

* Flask
* HTML
* CSS

---

## 🔍 Data Preprocessing

The following preprocessing steps were performed:

1. Handling missing values in TotalCharges.
2. Removing CustomerID column.
3. Label Encoding categorical variables.
4. Balancing dataset using SMOTE.
5. Feature Selection using:

   * Chi-Square Test
   * ANOVA Test
6. Feature Scaling using MinMaxScaler.

---

## 🤖 Machine Learning Models Evaluated

| Model                    | Accuracy |
| ------------------------ | -------- |
| XGBoost Classifier       | 85.70%   |
| Random Forest Classifier | 81.01%   |
| Decision Tree Classifier | 79.46%   |
| Logistic Regression      | 77.43%   |

### Best Model

✅ XGBoost Classifier

* Accuracy: 85.70%
* Cross Validation Score: 93.84%
* ROC-AUC Score: 85.70%

---

## 📈 Model Evaluation Metrics

* Accuracy Score
* Cross Validation Score
* ROC-AUC Score
* Confusion Matrix
* Classification Report
* ROC Curve

---

## 🌐 Web Application

The project is deployed using Flask and provides:

* Interactive User Interface
* Customer Information Form
* Real-Time Churn Prediction
* Responsive Design

## 🚀 How to Run the Project

### Clone Repository

```bash
git clone <repository-url>
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
python app.py
```

### Open Browser

```text
http://127.0.0.1:5000
```

---

## 📊 Key Business Insights

* Month-to-Month contract customers are more likely to churn.
* Customers with higher monthly charges show a higher churn tendency.
* Customers without Online Security and Tech Support services are more likely to leave.
* Long-term contract customers have significantly lower churn rates.