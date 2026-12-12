import os
import joblib
import numpy as np
import pandas as pd
import streamlit as st
from sklearn.metrics import (
    accuracy_score, confusion_matrix, precision_score,
    recall_score, f1_score
)

st.set_page_config(
    page_title="Scam App Detection",
    page_icon="🛡️",
    layout="wide"
)

MODEL_PATH = "models/scam_app_detector.pkl"
FEATURE_PATH = "models/feature_names.pkl"


@st.cache_resource
def load_model():
    model = joblib.load(MODEL_PATH)
    feature_names = joblib.load(FEATURE_PATH)
    return model, list(feature_names)


def make_demo_dataset(columns, rows=24):
    """Synthetic rows for testing the app interface, not real app evidence."""
    rng = np.random.default_rng(42)
    values = [rng.binomial(1, risk, size=len(columns))
              for risk in np.linspace(0.05, 0.65, rows)]
    demo = pd.DataFrame(values, columns=columns)
    demo.insert(0, "Application_ID",
                [f"DEMO-{i:03d}" for i in range(1, rows + 1)])
    return demo


def prepare_features(data, feature_names):
    features = data.drop(columns=["Result"], errors="ignore")
    missing = [name for name in feature_names if name not in features.columns]
    features = features.reindex(columns=feature_names, fill_value=0)
    features = features.apply(pd.to_numeric, errors="coerce").fillna(0)
    return features, missing


def map_actual_labels(values):
    mapping = {
        "0": 0, "safe": 0, "benign": 0,
        "1": 1, "malicious": 1, "malware": 1, "scam": 1
    }
    return values.astype(str).str.strip().str.lower().map(mapping)


if not os.path.exists(MODEL_PATH) or not os.path.exists(FEATURE_PATH):
    st.error("Model files not found. Check the models folder.")
    st.stop()

try:
    model, feature_names = load_model()
except Exception as error:
    st.error(f"Could not load the trained model: {error}")
    st.stop()

st.markdown("""
<style>
.block-container {padding-top: 2rem; padding-bottom: 2rem;}
[data-testid="stMetric"] {
    background: rgba(128,128,128,0.08);
    border: 1px solid rgba(128,128,128,0.18);
    padding: 16px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

st.title("🛡️ Scam App Detection System")
st.markdown("### Machine-learning-based Android application security")
st.write(
    "Analyze Android application permission patterns and identify "
    "applications classified as potentially malicious by the trained model."
)

st.sidebar.title("🛡️ Scam App Detection")
st.sidebar.caption("Android permission analysis")
page = st.sidebar.radio(
    "Navigation", ["Dashboard", "Scan Applications", "About"]
)
st.sidebar.divider()
st.sidebar.caption(f"Random Forest · {len(feature_names)} input features")


if page == "Dashboard":
    st.subheader("Model performance dashboard")
    st.caption("These figures are reported in this project's README.")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Accuracy", "96.9%")
    c2.metric("Precision", "97.4%")
    c3.metric("Recall", "96.4%")
    c4.metric("F1-score", "96.9%")

    metrics = pd.DataFrame(
        {"Score (%)": [96.9, 97.4, 96.4, 96.9]},
        index=["Accuracy", "Precision", "Recall", "F1-score"]
    )
    st.markdown("#### Reported evaluation metrics")
    st.bar_chart(metrics, y="Score (%)", height=280)

    left, right = st.columns(2)
    with left:
        st.markdown("#### Model information")
        st.write("**Algorithm:** Random Forest Classifier")
        st.write(f"**Input features:** {len(feature_names)}")
        st.write("**Input:** Android application permission data")
    with right:
        st.markdown("#### Metric definitions")
        st.write("- **Accuracy:** Overall proportion of correct predictions.")
        st.write("- **Precision:** How often malicious predictions are correct.")
        st.write("- **Recall:** How many malicious samples are detected.")
        st.write("- **F1-score:** Balance between precision and recall.")

    st.info(
        "These are the values documented in the project README. "
        "They are not recalculated from a newly uploaded dataset. "
        "Upload data with a ground-truth Result column to calculate "
        "metrics for that dataset."
    )


elif page == "Scan Applications":
    st.subheader("Scan Android application datasets")
    st.write("Upload a CSV or use synthetic demo data to test the interface.")

    demo_col, download_col = st.columns(2)
    with demo_col:
        if st.button("Load sample demo dataset", use_container_width=True):
            st.session_state["demo_dataset"] = make_demo_dataset(feature_names)
            st.success("Synthetic demo dataset loaded.")
    with download_col:
        sample = make_demo_dataset(feature_names)
        st.download_button(
            "Download sample CSV",
            data=sample.to_csv(index=False),
            file_name="scam_app_detection_sample.csv",
            mime="text/csv",
            use_container_width=True
        )

    uploaded_file = st.file_uploader(
        "Upload application permission CSV", type=["csv"]
    )

    data = None
    source_label = None
    if uploaded_file is not None:
        try:
            data = pd.read_csv(uploaded_file)
            source_label = uploaded_file.name
        except Exception as error:
            st.error(f"Could not read CSV: {error}")
    elif "demo_dataset" in st.session_state:
        data = st.session_state["demo_dataset"].copy()
        source_label = "Synthetic demo dataset"

    if data is None:
        st.info("Upload a CSV or click **Load sample demo dataset**.")
    else:
        st.success(f"Dataset ready: {source_label}")
        st.caption(
            f"{len(data):,} rows · {len(data.columns):,} columns. "
            "Synthetic demo rows are for interface testing only."
        )
        with st.expander("Preview input data"):
            st.dataframe(data.head(10), use_container_width=True)

        X, missing = prepare_features(data, feature_names)
        if missing:
            st.warning(
                f"{len(missing)} expected feature columns were missing and "
                "will be filled with 0. Check that your CSV matches the "
                "model's feature schema."
            )

        if st.button("Analyze applications", type="primary",
                     use_container_width=True):
            try:
                predictions = np.asarray(model.predict(X))
                probabilities = model.predict_proba(X)

                results = data.copy()
                results["Prediction"] = [
                    "Malicious" if int(value) == 1 else "Safe"
                    for value in predictions
                ]
                results["Model Score (%)"] = (
                    probabilities.max(axis=1) * 100
                ).round(2)

                malicious = int((predictions == 1).sum())
                safe = int((predictions == 0).sum())

                st.session_state["scan_results"] = results
                st.subheader("Detection summary")
                a, b, c = st.columns(3)
                a.metric("Applications scanned", len(results))
                b.metric("Classified safe", safe)
                c.metric("Classified malicious", malicious)

                chart = pd.DataFrame(
                    {"Applications": [safe, malicious]},
                    index=["Safe", "Malicious"]
                )
                st.markdown("#### Prediction distribution")
                st.bar_chart(chart, y="Applications", height=220)

                st.markdown("#### Application-level results")
                st.dataframe(results, use_container_width=True, hide_index=True)
                st.download_button(
                    "Download scan results",
                    data=results.to_csv(index=False),
                    file_name="scam_detection_results.csv",
                    mime="text/csv"
                )

                # Only calculate evaluation metrics when real labels are supplied.
                if "Result" in data.columns:
                    actual = map_actual_labels(data["Result"])
                    if actual.isna().any():
                        st.warning(
                            "Some Result labels could not be recognized. "
                            "Use 0=Safe and 1=Malicious, or the words "
                            "Safe and Malicious, to calculate evaluation metrics."
                        )
                    else:
                        actual = actual.astype(int).to_numpy()
                        predicted = predictions.astype(int)
                        cm = confusion_matrix(actual, predicted, labels=[0, 1])

                        st.markdown("#### Evaluation against supplied labels")
                        e1, e2, e3, e4 = st.columns(4)
                        e1.metric("Accuracy",
                                  f"{accuracy_score(actual, predicted) * 100:.2f}%")
                        e2.metric("Precision",
                                  f"{precision_score(actual, predicted, zero_division=0) * 100:.2f}%")
                        e3.metric("Recall",
                                  f"{recall_score(actual, predicted, zero_division=0) * 100:.2f}%")
                        e4.metric("F1-score",
                                  f"{f1_score(actual, predicted, zero_division=0) * 100:.2f}%")

                        matrix = pd.DataFrame(
                            cm,
                            index=["Actual Safe", "Actual Malicious"],
                            columns=["Predicted Safe", "Predicted Malicious"]
                        )
                        st.markdown("**Confusion matrix**")
                        st.dataframe(matrix, use_container_width=True)

                st.warning(
                    "Research prototype only. A Safe prediction does not "
                    "guarantee that an Android application is harmless."
                )
            except Exception as error:
                st.error(f"Analysis failed: {error}")


elif page == "About":
    st.subheader("About this project")
    st.write(
        "Scam App Detection is a machine-learning research prototype that "
        "classifies Android applications using permission-pattern features."
    )
    st.markdown("#### Technology")
    st.write("- Random Forest Classifier")
    st.write("- Python, Pandas, NumPy and Scikit-learn")
    st.write("- Streamlit")
    st.markdown("#### Reported evaluation")
    st.write(
        "The project README documents accuracy 96.9%, precision 97.4%, "
        "recall 96.4% and F1-score 96.9%."
    )
    st.warning(
        "This is not a complete Android malware scanner. It analyzes supplied "
        "permission data only. Predictions are not a guarantee that an app is safe."
    )

st.divider()
st.caption("Scam App Detection | Machine Learning Research Prototype")
