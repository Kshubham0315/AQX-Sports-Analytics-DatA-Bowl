import streamlit as st
import pandas as pd
import joblib
import os

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="DeepPitch: NBA Analytics",
    page_icon="🏀",
    layout="centered"
)

st.title("🏀 DeepPitch: NBA Finals Prediction")
st.write("""
**AQX Sports Analytics Data Bowl 2.0** This dashboard uses a Random Forest machine learning model to analyze historical NBA Finals statistics and predict whether the series will end in a **Sweep** (a dominant 4-0 victory).
""")

# --- MODEL & DATA LOADING ---
MODEL_PATH = "src/model/weights/random_forest_model.pkl"
FEATURES_PATH = "src/model/weights/model_features.pkl"

@st.cache_resource
def load_model():
    # Load the trained model and feature list if they exist
    if os.path.exists(MODEL_PATH) and os.path.exists(FEATURES_PATH):
        model = joblib.load(MODEL_PATH)
        features = joblib.load(FEATURES_PATH)
        return model, features
    return None, None

model, features = load_model()

if model is None:
    st.error("⚠️ Model not found. Please ensure the training script has been executed successfully.")
else:
    st.sidebar.header("⚙️ Match Parameters")
    st.sidebar.write("Adjust the key statistics:")

    # Dynamically create input fields based on the model's required features
    input_data = {}
    for feature in features:
        # Format feature names for better readability in the UI
        display_name = feature.replace("_encoded", "").replace("_", " ")
        input_data[feature] = st.sidebar.number_input(
            display_name,
            value=0.0,
            step=1.0
        )

    # --- PREDICTION ---
    if st.button("🔮 Predict Result"):
        # Convert user inputs into a DataFrame for prediction
        df_input = pd.DataFrame([input_data])

        # Generate prediction and prediction probabilities
        prediction = model.predict(df_input)[0]
        probability = model.predict_proba(df_input)[0]

        st.divider()
        st.subheader("📊 Analysis Result")

        # Display the prediction result
        # Assumption: 1 = Sweep, 0 = No Sweep
        if prediction == 1:
            st.success(
                "🧹 **Prediction: SWEEP (4-0)!** The team has a high probability of dominating the series."
            )
        else:
            st.info(
                "⚔️ **Prediction: NO SWEEP.** The series is expected to be closely contested."
            )

        # Display the model's confidence score
        confidence = max(probability) * 100
        st.write(f"**Model Confidence:** {confidence:.1f}%")

        st.divider()

        # Explain the practical use of the prediction
        st.write(
            "💡 **Practical Application:** This tool helps sports analysts, coaches, and basketball enthusiasts estimate the likelihood of a complete series domination in the NBA Finals using historical performance metrics."
        )