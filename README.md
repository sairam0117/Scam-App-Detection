# 🛡️ Scam App Detection System

### Machine Learning-Based Android Application Security

A machine learning research prototype that analyzes Android application permission patterns and classifies applications as potentially Safe or Malicious using a Random Forest Classifier.

## 🚀 Live Demo

[Launch Scam App Detection](https://scam-app-detection-jpmkjm7yde8vmfaxmsp48h.streamlit.app/)

## 📌 Project Overview

Android applications request different permissions to access device features and user information. Some applications may misuse these permissions.

This project uses machine learning to analyze application permission data and identify potentially malicious applications.

## ✨ Features

- Machine learning-based application classification.
- Random Forest Classifier.
- 86 input permission features.
- CSV dataset upload.
- Safe and Malicious predictions.
- Prediction confidence scores.
- Evaluation metrics and confusion matrix when actual labels are supplied.
- Downloadable prediction results.
- Interactive Streamlit dashboard.

## 🧠 Machine Learning Model

**Algorithm:** Random Forest Classifier

**Evaluation Metrics (reported project results):**

| Metric | Score |
|---|---:|
| Accuracy | 96.9% |
| Precision | 97.4% |
| Recall | 96.4% |
| F1-score | 96.9% |

These are the documented project metrics, not a guarantee of performance on new datasets.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Joblib
- Streamlit
- Git and GitHub

## 📂 Project Structure

```text
Scam-App-Detection/
│
├── models/
│   ├── feature_names.pkl
│   └── scam_app_detector.pkl
│
├── app.py
├── README.md
├── requirements.txt
├── runtime.txt
└── .gitignore
```

## ⚙️ Installation and Setup

Clone the repository:

```bash
git clone https://github.com/sairam0117/Scam-App-Detection.git
```

Open the project directory:

```bash
cd Scam-App-Detection
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## 📊 How to Use

1. Open the live application.
2. Navigate to Scan Applications.
3. Upload an Android application permission dataset in CSV format.
4. Review the uploaded data.
5. Click Analyze Applications.
6. View Safe and Malicious classifications.
7. Download the prediction results.

A synthetic demo dataset is also available for testing the interface.

## ⚠️ Limitations

This project is a machine learning research prototype, not a complete Android malware scanner.

- Predictions depend on the supplied permission features.
- Missing input features are filled with zero by the application.
- A Safe prediction does not guarantee that an application is harmless.
- Reported model metrics do not guarantee real-world detection performance.

## 👨‍💻 Author

**Sairam Dale**

GitHub: [@sairam0117](https://github.com/sairam0117)

## 📜 Disclaimer

Developed for educational and research purposes. This system should be used as an initial permission-analysis tool, not as a replacement for professional mobile security software.
