from flask import Flask, render_template, request
import pandas as pd
import numpy as np
import joblib
from sklearn.preprocessing import StandardScaler

app = Flask(__name__)
model = joblib.load("model/xgb_credit_fraud.pkl")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    file = request.files['file']

    if not file:
        return "❌ No file uploaded!", 400

    df = pd.read_csv(file)

    # If Amount & Time exist, scale them
    if "Amount" in df.columns and "Time" in df.columns:
        df['scaled_amount'] = StandardScaler().fit_transform(df[['Amount']])
        df['scaled_time'] = StandardScaler().fit_transform(df[['Time']])
        df.drop(['Amount', 'Time'], axis=1, inplace=True)

    # Drop 'Class' if it exists
    if 'Class' in df.columns:
        df = df.drop('Class', axis=1)

    preds = model.predict(df)
    probs = model.predict_proba(df)[:, 1]  # Probability of fraud

    # Create a results dataframe with fraud prediction and risk percentage
    results_df = pd.DataFrame({
        'Transaction': range(1, len(df) + 1),
        'Status': ['Fraud' if pred == 1 else 'Not Fraud' for pred in preds],
        'Fraud Risk %': (probs * 100).round(2)
    })

    fraud_count = preds.sum()
    total = len(df)
    fraud_percent = (fraud_count / total) * 100
    overall_risk_percent = (probs.mean() * 100).round(2)  # Average fraud risk across all transactions

    return render_template(
        'results.html',
        tables=[results_df.head(20).to_html(classes='data', index=False)],
        fraud_count=fraud_count,
        total=total,
        fraud_percent=round(fraud_percent, 2),
        overall_risk_percent=overall_risk_percent
    )

if __name__ == '__main__':
    app.run(debug=True)
