# 🛡️ Scam App Detection System

### Machine Learning-Based Android Application Security

A machine learning research prototype that analyzes Android application permission patterns and classifies applications as potentially **Safe** or **Malicious** using a Random Forest Classifier.

## 🚀 Live Demo

[Launch Scam App Detection](https://scam-app-detection-jpmkjm7yde8vmfaxmsp48h.streamlit.app/)

## 🖥️ Application Screenshots

### Dashboard
![Dashboard](dashboard.png)

### Scan Applications
![Scan Applications](scan-applications.png)

### Evaluation Metrics
![Evaluation Metrics](scan-applications1.png)

## ✨ Features

- Random Forest classification.
- 86 Android permission features.
- CSV dataset upload.
- Safe and Malicious predictions.
- Prediction confidence scores.
- Evaluation metrics and confusion matrix.
- Downloadable scan results.
- Interactive Streamlit dashboard.

## 🧠 Model Performance

| Metric | Score |
|---|---:|
| Accuracy | 96.9% |
| Precision | 97.4% |
| Recall | 96.4% |
| F1-score | 96.9% |

*These are the documented project metrics, not guaranteed results on new datasets.*

## 🛠️ Technologies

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
├── models/
│   ├── feature_names.pkl
│   └── scam_app_detector.pkl
├── dashboard.png
├── scan-applications.png
├── scan-applications1.png
├── app.py
├── README.md
├── requirements.txt
├── runtime.txt
└── .gitignore
```

## ⚙️ Installation

```bash
git clone https://github.com/sairam0117/Scam-App-Detection.git

cd Scam-App-Detection

python -m venv .venv

.venv\Scripts\activate

pip install -r requirements.txt

streamlit run app.py
```

## 📊 How to Use

1. Open the application.
2. Select Scan Applications.
3. Upload an Android permission dataset in CSV format.
4. Click Analyze Applications.
5. Review the predictions.
6. Download the results.
7. Review evaluation metrics if actual labels are provided.

## ⚠️ Limitations

- Predictions depend on supplied permission features.
- Missing features are filled with zero.
- A Safe prediction does not guarantee an application is harmless.
- This is a research prototype, not a complete Android malware scanner.
- Synthetic demo data is for interface testing only.

## 👨‍💻 Author

**Sairam Dale**

GitHub: [@sairam0117](https://github.com/sairam0117)

## 📜 Disclaimer

Developed for educational and research purposes. This system is not a replacement for professional mobile security software.
