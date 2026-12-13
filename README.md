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

## 🔬 OfEd Evaluation – Model Validation

This evaluation examines the Random Forest classifier using the UCI NATICUSdroid Android Permissions Dataset. It evaluates how effectively Android permission patterns distinguish benign applications from malicious applications.

### Dataset and Preprocessing

- Original dataset: 29,332 records with 86 Android permission features.
- Target column: `Result`.
- `Result = 0`: Benign (Safe).
- `Result = 1`: Malware (Malicious).
- Application-export columns such as `Prediction` and `Model Score (%)` were excluded to prevent data leakage.
- Records belonging to 96 permission vectors with conflicting labels were excluded, leaving 23,708 records.

### Training and Testing Strategy

A stratified, group-aware 80/20 split was used:

- Training records: 18,967.
- Testing records: 4,741.
- Identical permission vectors were kept within the same split to reduce data leakage.

### Model Comparison

| Metric | Majority Baseline | Random Forest |
|---|---:|---:|
| Accuracy | 56.78% | 97.79% |
| Precision | 56.78% | 98.14% |
| Recall | 100.00% | 97.96% |
| F1-score | 72.43% | 98.05% |
| Missed Malware | 0 | 55 |

The majority baseline predicts every application as malicious. Although it misses no malware, it incorrectly flags 2,049 benign applications.

### Random Forest Confusion Matrix

| Actual / Predicted | Benign | Malware |
|---|---:|---:|
| Benign | 1,999 | 50 |
| Malware | 55 | 2,637 |

The model correctly classified 1,999 benign applications and 2,637 malicious applications.

### Evaluation Artifacts

Detailed evaluation files are available in the repository's `evaluation/` directory:

- [Corrected Evaluation Notebook](Scam_App_Detection_Evaluation_.ipynb)
- [Evaluation Report PDF](Scam_App_Detection_Evaluation.pdf)
- [Evaluation Report Word](Scam_App_Detection_Report.docx)
- [Model Comparison CSV](scam_app_model_comparison.csv)
- [Top 10 Permissions CSV](scam_app_top10_permissions.csv)
- [Project PDF](Scam_App_Detection_.pdf)`

### Conclusion

The Random Forest model achieved 97.79% accuracy on the held-out test set and substantially outperformed the majority-class baseline. However, it missed 55 malicious applications, demonstrating that permission-based classification is not sufficient as a standalone security solution.

**Dataset Source:** [UCI NATICUSdroid Android Permissions Dataset](https://archive.ics.uci.edu/dataset/722/naticusdroid+android+permissions+dataset) — DOI: 10.24432/C5FS64.

**Evaluation Reference:** [OpenAI Evals Framework](https://github.com/openai/evals) — consulted for general evaluation and reproducibility principles. This project uses scikit-learn evaluation, not the OpenAI Evals framework.

*Note: The existing Model Performance figures (96.9% accuracy) describe an earlier, separate project evaluation. They should not be interpreted as results from this corrected group-aware test split.*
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
