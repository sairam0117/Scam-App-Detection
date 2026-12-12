
import streamlit as st
import pandas as pd
import joblib
import os

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Scam App Detection",
    page_icon="🛡️",
    layout="wide"
)

# --------------------------------
# LOAD TRAINED MODEL
# --------------------------------

MODEL_PATH = "models/scam_app_detector.pkl"
FEATURE_PATH = "models/feature_names.pkl"

@st.cache_resource
def load_model():
    model = joblib.load(MODEL_PATH)
    feature_names = joblib.load(FEATURE_PATH)
    return model, feature_names

if not os.path.exists(MODEL_PATH) or not os.path.exists(FEATURE_PATH):
    st.error("Model files not found. Check your models folder.")
    st.stop()

model, feature_names = load_model()

# --------------------------------
# APPLICATION HEADER
# --------------------------------

st.title("🛡️ Scam App Detection System")

st.markdown(
    "### Machine Learning Based Android Application Security"
)

st.write(
    "Upload an Android application permission dataset "
    "to identify potentially malicious applications."
)

st.divider()

# --------------------------------
# SIDEBAR
# --------------------------------

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Page",
    ["Dashboard", "Scan Applications", "About"]
)

# --------------------------------
# DASHBOARD
# --------------------------------

if page == "Dashboard":

    st.subheader("Model Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("Algorithm", "Random Forest")
    col2.metric("Model Accuracy", "96.9%")
    col3.metric("Input Features", len(feature_names))

    st.info(
        "The model was trained using Android application "
        "permission data."
    )

# --------------------------------
# SCAN APPLICATIONS
# --------------------------------

elif page == "Scan Applications":

    st.subheader("Upload Application Dataset")

    uploaded_file = st.file_uploader(
        "Upload CSV file",
        type=["csv"]
    )

    if uploaded_file is not None:

        try:
            df = pd.read_csv(uploaded_file)

            st.success("Dataset uploaded successfully!")

            st.write("Dataset Preview")
            st.dataframe(df.head())

            # Remove target column if present
            X = df.drop(
                columns=["Result"],
                errors="ignore"
            )

            # Match training feature names and order
            X = X.reindex(
                columns=feature_names,
                fill_value=0
            )

            # Convert inputs to numeric
            X = X.apply(
                pd.to_numeric,
                errors="coerce"
            ).fillna(0)

            if st.button("Analyze Applications"):

                predictions = model.predict(X)

                probabilities = model.predict_proba(X)

                results = df.copy()

                results["Prediction"] = [
                    "Malicious" if prediction == 1 else "Safe"
                    for prediction in predictions
                ]

                results["Model Score (%)"] = (
                    probabilities.max(axis=1) * 100
                ).round(2)

                st.subheader("Detection Results")

                st.dataframe(
                    results[["Prediction", "Model Score (%)"]],
                    use_container_width=True
                )

                malicious = int((predictions == 1).sum())
                safe = int((predictions == 0).sum())

                col1, col2 = st.columns(2)

                col1.metric("Safe Applications", safe)
                col2.metric("Malicious Applications", malicious)

                st.download_button(
                    "Download Results",
                    data=results.to_csv(index=False),
                    file_name="scam_detection_results.csv",
                    mime="text/csv"
                )

        except Exception as e:
            st.error(f"Error processing dataset: {e}")

# --------------------------------
# ABOUT
# --------------------------------

elif page == "About":

    st.subheader("About This Project")

    st.write("""
    Scam App Detection is a machine learning project
    designed to classify Android applications based
    on their permission patterns.

    Machine Learning Algorithm:
    - Random Forest Classifier

    Evaluation Metrics:
    - Accuracy
    - Precision
    - Recall
    - F1 Score

    The system provides predictions based on the
    permission features supplied by the user.
    """)

    st.warning(
        "This is a research prototype, not a complete "
        "mobile malware scanner. Predictions are not "
        "a guarantee that an application is safe."
    )

st.divider()

st.caption("Scam App Detection | Machine Learning Project")
