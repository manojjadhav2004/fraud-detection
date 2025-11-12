# 💳 Credit Card Fraud Detection System

A machine learning-based web application for detecting fraudulent credit card transactions using XGBoost classifier. This system provides real-time fraud detection with risk assessment through an intuitive web interface.

## 🎯 Features

- **Real-time Fraud Detection**: Upload CSV files and instantly get fraud predictions
- **Risk Assessment**: Each transaction is assigned a fraud risk percentage (0-100%)
- **Clear Results Display**: 
  - Overall fraud risk percentage
  - Individual transaction status (Fraud/Not Fraud)
  - Fraud risk percentage per transaction
  - Summary statistics (total transactions, fraud count, fraud percentage)
- **User-Friendly Web Interface**: Clean and modern UI for easy interaction
- **Batch Processing**: Process multiple transactions at once from CSV files

## 🏗️ Project Structure

```
credit-card-fraud-detection/
│
├── app.py                 # Flask web application (main application)
├── requirements.txt       # Python dependencies
├── README.md              # Project documentation
├── model/
│   ├── train_model.py     # Model training script
│   └── xgb_credit_fraud.pkl  # Trained XGBoost model
├── templates/
│   ├── index.html         # Home page (file upload)
│   └── results.html       # Results display page
└── static/
    └── style.css          # CSS stylesheet
```

## 🚀 Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd credit-card-fraud-detection
```

### Step 2: Install Dependencies

Create a virtual environment (recommended):

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

Install required packages:

```bash
pip install -r requirements.txt
```

This will install all necessary dependencies:
- Flask (web framework)
- pandas (data manipulation)
- numpy (numerical computing)
- scikit-learn (machine learning utilities)
- xgboost (gradient boosting algorithm)
- joblib (model serialization)
- matplotlib & seaborn (for model training visualizations)

### Step 3: Verify Model File

Ensure the trained model file exists at `model/xgb_credit_fraud.pkl`. If not, you'll need to train the model first (see Model Training section).

## 📖 Usage

### Running the Web Application

1. Start the Flask server:

```bash
python app.py
```

2. Open your web browser and navigate to:

```
http://localhost:5000
```

3. Upload a CSV file containing transaction data:
   - Click "Choose File" and select your CSV file
   - Click "Upload & Detect"
   - View the fraud detection results

### CSV File Format

The CSV file should contain transaction features. The application expects:
- Feature columns (V1, V2, V3, ..., V28) - PCA transformed features
- Optional: `Amount` and `Time` columns (will be scaled automatically)
- Optional: `Class` column (will be automatically removed if present)

**Note**: The exact feature names may vary depending on your dataset. The model expects the same features it was trained on.

### Example CSV Structure

```csv
V1,V2,V3,...,V28,Amount,Time
-1.359807134,-0.072781173,2.536346738,...,0.133558377,149.62,0
1.191857111,0.266150712,0.166480113,...,-0.008983099,2.69,0
...
```

## 🤖 Model Training

If you need to train a new model or retrain the existing one:

1. Prepare your dataset:
   - Place your credit card dataset CSV file
   - Update the file path in `model/train_model.py` (line 30)

2. Run the training script:

```bash
python model/train_model.py
```

The training script will:
- Load and preprocess the dataset
- Scale Amount and Time features
- Balance the dataset (equal fraud/non-fraud samples)
- Train an XGBoost classifier
- Evaluate the model (F1 Score, PR-AUC, ROC-AUC)
- Generate visualization plots (confusion matrix, ROC curve, PR curve, feature importance)
- Save the trained model to `model/xgb_credit_fraud.pkl`

### Model Evaluation Metrics

The training script evaluates the model using:
- **F1 Score**: Harmonic mean of precision and recall
- **PR-AUC**: Precision-Recall Area Under Curve (important for imbalanced datasets)
- **ROC-AUC**: Receiver Operating Characteristic Area Under Curve
- **Classification Report**: Detailed precision, recall, and F1-score for each class

## 🛠️ Technologies Used

- **Python 3.7+**: Programming language
- **Flask**: Web framework for the application
- **XGBoost**: Gradient boosting machine learning algorithm
- **scikit-learn**: Machine learning utilities (StandardScaler, metrics)
- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computing
- **joblib**: Model serialization (saving/loading trained models)
- **HTML/CSS**: Frontend interface

## 📊 How It Works

1. **Data Preprocessing**:
   - Scales `Amount` and `Time` features using StandardScaler
   - Removes the `Class` column if present (ground truth labels)

2. **Prediction**:
   - Loads the trained XGBoost model
   - Predicts fraud status (0 = Not Fraud, 1 = Fraud) for each transaction
   - Calculates fraud probability for risk assessment

3. **Results Display**:
   - Shows overall fraud risk percentage (average risk across all transactions)
   - Displays individual transaction predictions with risk percentages
   - Provides summary statistics (total transactions, fraud count, fraud percentage)

## 🎨 Features Overview

### Home Page (`index.html`)
- File upload interface
- Simple and intuitive design
- Accepts CSV files only

### Results Page (`results.html`)
- **Overall Fraud Risk**: Prominently displayed average fraud risk percentage
- **Summary Statistics**: 
  - Total transactions processed
  - Number of fraudulent transactions detected
  - Percentage of fraudulent transactions
  - Number of safe transactions
- **Transaction Details Table**: 
  - Transaction number
  - Status (Fraud/Not Fraud)
  - Fraud Risk % (0-100%)

## 📝 Notes

- The application displays the first 20 transactions in the results table for better readability
- The model uses XGBoost, which is effective for handling imbalanced datasets
- Feature scaling is automatically applied to Amount and Time columns
- The model expects the same feature structure it was trained on

## 🔒 Security Considerations

- This is a demonstration project. For production use:
  - Implement proper authentication and authorization
  - Add input validation and sanitization
  - Use HTTPS for secure data transmission
  - Implement rate limiting
  - Add logging and monitoring
  - Handle sensitive data according to regulations (PCI DSS compliance)

## 📄 License

This project is provided as-is for educational and demonstration purposes.

## 👤 Author

Created for credit card fraud detection using machine learning.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

## 📧 Support

For questions or issues, please open an issue in the repository.

---

**Disclaimer**: This tool is for educational and demonstration purposes. Always verify predictions with proper fraud analysis procedures in real-world applications.

