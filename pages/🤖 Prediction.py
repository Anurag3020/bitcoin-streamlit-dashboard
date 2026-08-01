import streamlit as st
import pandas as pd
import plotly.express as px
import joblib
from pathlib import Path

# ===================================================
# PAGE CONFIG
# ===================================================

st.set_page_config(
    page_title="Bitcoin Prediction",
    page_icon="₿",
    layout="wide"
)

# ===================================================
# LOAD MODELS
# ===================================================

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models"

if not MODEL_PATH.exists():
    st.error("Models folder not found.")
    st.stop()

try:

    rf_model = joblib.load(MODEL_PATH / "btc_rf_model.pkl")
    lr_model = joblib.load(MODEL_PATH / "btc_lr_model.pkl")
    feature_cols = joblib.load(MODEL_PATH / "btc_feature_cols.pkl")

    try:
        scaler = joblib.load(MODEL_PATH / "btc_scaler.pkl")
    except:
        scaler = None

except Exception as e:

    st.error(f"Unable to load models.\n\n{e}")
    st.stop()

# ===================================================
# HEADER
# ===================================================

st.title("₿ Bitcoin Price Direction Prediction")

st.caption(
    "Predict whether the next Bitcoin price movement is likely to be Bullish or Bearish using Machine Learning."
)

st.divider()

# ===================================================
# MODEL PERFORMANCE
# ===================================================

st.subheader("📊 Model Performance")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric(
        "🌳 Random Forest AUC",
        "55.8%"
    )

with c2:
    st.metric(
        "📈 Logistic Regression AUC",
        "54.5%"
    )

with c3:
    st.metric(
        "🎯 Target",
        "Bull / Bear"
    )

with c4:
    st.metric(
        "🧮 Input Features",
        len(feature_cols)
    )

st.divider()

# ===================================================
# MODEL SELECTION
# ===================================================

left, right = st.columns([2, 1])

with left:

    model_name = st.selectbox(
        "🤖 Select Prediction Model",
        [
            "Random Forest",
            "Logistic Regression"
        ]
    )

with right:

    if model_name == "Random Forest":
        st.success("🌳 Recommended")
    else:
        st.info("📈 Baseline Model")

# ===================================================
# EXPLANATION
# ===================================================

with st.expander("📖 What do Bullish and Bearish mean?"):

    st.markdown("""

### 🟢 Bullish

The model predicts that the next Bitcoin candle is likely to close **higher** than the current candle.

---

### 🔴 Bearish

The model predicts that the next Bitcoin candle is likely to close **lower** than the current candle.

""")

st.divider()

# ===================================================
# TABS
# ===================================================

tab1, tab2 = st.tabs(
    [
        "📈 Quick Prediction",
        "⚙️ Advanced Prediction"
    ]
)

# ===================================================
# QUICK PREDICTION
# ===================================================

with tab1:

    with st.container(border=True):

        st.subheader("Market Indicators")

        col1, col2 = st.columns(2)

        # ==========================================
        # LEFT COLUMN
        # ==========================================

        with col1:

            st.markdown("### 📈 Recent Returns")

            prev_return_1 = st.number_input(
                "Last Return (1 Period)",
                value=0.0,
                format="%.5f"
            )

            prev_return_2 = st.number_input(
                "Last Return (2 Periods)",
                value=0.0,
                format="%.5f"
            )

            prev_return_3 = st.number_input(
                "Last Return (3 Periods)",
                value=0.0,
                format="%.5f"
            )

            prev_return_5 = st.number_input(
                "Last Return (5 Periods)",
                value=0.0,
                format="%.5f"
            )

            prev_return_10 = st.number_input(
                "Last Return (10 Periods)",
                value=0.0,
                format="%.5f"
            )

            st.markdown("---")

            st.markdown("### 📊 Trend Indicators")

            rolling_mean_5 = st.number_input(
                "5-Period Moving Average",
                value=0.0
            )

            rolling_mean_20 = st.number_input(
                "20-Period Moving Average",
                value=0.0
            )

            price_vs_ma5 = st.number_input(
                "Price vs MA (5)",
                value=0.0
            )

            price_vs_ma20 = st.number_input(
                "Price vs MA (20)",
                value=0.0
            )

        # ==========================================
        # RIGHT COLUMN
        # ==========================================

        with col2:

            st.markdown("### 📉 Volatility")

            rolling_std_5 = st.number_input(
                "5-Period Volatility",
                value=0.0
            )

            rolling_std_20 = st.number_input(
                "20-Period Volatility",
                value=0.0
            )

            price_range_pct = st.number_input(
                "Price Range (%)",
                value=0.0
            )

            st.markdown("---")

            st.markdown("### 📦 Market Context")

            volume_change = st.number_input(
                "Trading Volume Change",
                value=0.0
            )

            hour = st.slider(
                "Trading Hour",
                min_value=0,
                max_value=23,
                value=12
            )

            days = {
                "Monday": 0,
                "Tuesday": 1,
                "Wednesday": 2,
                "Thursday": 3,
                "Friday": 4,
                "Saturday": 5,
                "Sunday": 6
            }

            selected_day = st.selectbox(
                "Trading Day",
                list(days.keys())
            )

            day_of_week = days[selected_day]

            trend = {
                "📉 Bearish": 0,
                "📈 Bullish": 1
            }

            selected_trend = st.selectbox(
                "Previous Market Direction",
                list(trend.keys())
            )

            prev_direction = trend[selected_trend]

        st.markdown("")

        predict = st.button(
            "🚀 Predict Bitcoin Trend",
            type="primary",
            use_container_width=True
        )

# ===================================================
# PREDICTION
# ===================================================

if predict:

    with st.spinner("Generating prediction..."):

        input_data = pd.DataFrame(
            [[
                prev_return_1,
                prev_return_2,
                prev_return_3,
                prev_return_5,
                prev_return_10,
                rolling_mean_5,
                rolling_mean_20,
                rolling_std_5,
                rolling_std_20,
                price_vs_ma5,
                price_vs_ma20,
                volume_change,
                price_range_pct,
                hour,
                day_of_week,
                prev_direction
            ]],
            columns=feature_cols
        )

        if model_name == "Random Forest":

            prediction = rf_model.predict(input_data)[0]
            probability = rf_model.predict_proba(input_data)[0]

        else:

            if scaler is not None:
                input_scaled = scaler.transform(input_data)
            else:
                input_scaled = input_data

            prediction = lr_model.predict(input_scaled)[0]
            probability = lr_model.predict_proba(input_scaled)[0]

        confidence = probability.max() * 100

    st.divider()

    st.header("📊 Prediction Result")

    # ===============================================
    # RESULT
    # ===============================================

    if prediction == 1:

        st.success("🟢 Bullish Market Signal")

        st.markdown("""
The selected model predicts that **Bitcoin price is likely to move upward** during the next trading period.

This indicates that buying pressure is currently stronger than selling pressure.
""")

        recommendation = "🟢 BUY / LONG"

        st.balloons()

    else:

        st.error("🔴 Bearish Market Signal")

        st.markdown("""
The selected model predicts that **Bitcoin price is likely to move downward** during the next trading period.

This indicates that selling pressure is currently stronger than buying pressure.
""")

        recommendation = "🔴 SELL / SHORT"

    # ===============================================
    # METRICS
    # ===============================================

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric(
            "🎯 Confidence",
            f"{confidence:.2f}%"
        )

    with c2:
        st.metric(
            "🤖 Model Used",
            model_name
        )

    with c3:
        st.metric(
            "💡 Recommendation",
            recommendation
        )

    st.progress(confidence / 100)

    # ===============================================
    # PROBABILITY CHART
    # ===============================================

    st.subheader("📈 Prediction Probabilities")

    prob_df = pd.DataFrame({
        "Market Direction": [
            "📉 Bearish",
            "📈 Bullish"
        ],
        "Probability": [
            probability[0] * 100,
            probability[1] * 100
        ]
    })

    fig = px.bar(
        prob_df,
        x="Probability",
        y="Market Direction",
        orientation="h",
        text="Probability",
        color="Market Direction",
        template="plotly_dark"
    )

    fig.update_traces(
        texttemplate="%{text:.2f}%",
        textposition="outside"
    )

    fig.update_layout(
        title="Prediction Confidence",
        xaxis_title="Probability (%)",
        yaxis_title="",
        showlegend=False,
        height=350,
        margin=dict(l=20, r=20, t=60, b=20)
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # ===============================================
    # PREDICTION SUMMARY
    # ===============================================

    st.success(f"""
### 📌 Prediction Summary

- **Model Used:** {model_name}
- **Market Direction:** {"Bullish 📈" if prediction == 1 else "Bearish 📉"}
- **Confidence:** {confidence:.2f}%
- **Recommendation:** {recommendation}
""")

    # ===============================================
    # FEATURE IMPORTANCE
    # ===============================================

    st.subheader("📌 Feature Importance")

    st.image(
        str(BASE_DIR / "images" / "btc_feature_importance.png"),
        use_container_width=True
    )

    # ===============================================
    # MODEL EVALUATION
    # ===============================================

    st.subheader("🧪 Model Evaluation")

    col1, col2 = st.columns(2)

    with col1:

        st.image(
            str(BASE_DIR / "images" / "btc_confusion_matrices.png"),
            caption="Confusion Matrix",
            use_container_width=True
        )

    with col2:

        st.image(
            str(BASE_DIR / "images" / "btc_roc_curve.png"),
            caption="ROC Curve",
            use_container_width=True
        )

    # ===============================================
    # INTERPRETATION
    # ===============================================

    st.info(f"""
### 💡 Interpretation

The **{model_name}** model predicts a **{"Bullish" if prediction == 1 else "Bearish"}** market with a confidence score of **{confidence:.2f}%**.

The prediction is generated using historical Bitcoin market data and is intended for **educational and portfolio purposes only**.
""")

# ===================================================
# ADVANCED PREDICTION
# ===================================================

with tab2:

    st.info("""
### 📂 CSV Upload Requirements

The uploaded CSV must contain all **16 input features** used during model training.

Required Feature Categories:

- Previous Returns (1, 2, 3, 5 & 10)
- Moving Averages (5 & 20)
- Volatility (5 & 20)
- Price vs Moving Average
- Trading Volume Change
- Price Range (%)
- Trading Hour
- Trading Day
- Previous Market Direction
""")

    st.header("📂 Batch Prediction")

    uploaded_file = st.file_uploader(
        "Upload CSV File",
        type=["csv"]
    )

    if uploaded_file is not None:

        try:

            df = pd.read_csv(uploaded_file)

            st.success(
                f"Successfully loaded **{len(df):,} records**."
            )

            st.subheader("📄 Dataset Preview")

            st.dataframe(
                df.head(),
                use_container_width=True
            )

            missing_cols = [
                col for col in feature_cols
                if col not in df.columns
            ]

            if missing_cols:

                st.error(
                    "The uploaded file is missing the following required columns:"
                )

                st.write(missing_cols)

            else:

                if model_name == "Random Forest":

                    predictions = rf_model.predict(df)
                    probabilities = rf_model.predict_proba(df)

                else:

                    if scaler is not None:
                        df_scaled = scaler.transform(df)
                    else:
                        df_scaled = df

                    predictions = lr_model.predict(df_scaled)
                    probabilities = lr_model.predict_proba(df_scaled)

                result_df = df.copy()

                result_df["Prediction"] = [
                    "Bullish 📈" if p == 1 else "Bearish 📉"
                    for p in predictions
                ]

                result_df["Confidence (%)"] = (
                    probabilities.max(axis=1) * 100
                ).round(2)

                st.subheader("📊 Batch Prediction Results")

                st.success(
                    f"Generated predictions for **{len(result_df):,} records**."
                )

                st.dataframe(
                    result_df.head(20),
                    use_container_width=True,
                    hide_index=True
                )

                summary = (
                    result_df["Prediction"]
                    .value_counts()
                    .reset_index()
                )

                summary.columns = [
                    "Prediction",
                    "Count"
                ]

                fig = px.pie(
                    summary,
                    names="Prediction",
                    values="Count",
                    title="Prediction Distribution",
                    hole=0.45,
                    template="plotly_dark"
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

                bullish = (predictions == 1).sum()
                bearish = (predictions == 0).sum()

                c1, c2 = st.columns(2)

                with c1:
                    st.metric(
                        "🟢 Bullish Predictions",
                        bullish
                    )

                with c2:
                    st.metric(
                        "🔴 Bearish Predictions",
                        bearish
                    )

                csv = result_df.to_csv(
                    index=False
                ).encode("utf-8")

                st.download_button(
                    label="📥 Download Prediction Results",
                    data=csv,
                    file_name="bitcoin_predictions.csv",
                    mime="text/csv",
                    use_container_width=True
                )

        except Exception as e:

            st.error(
                f"Error while processing the uploaded file.\n\n{e}"
            )

    else:

        st.info("""
Upload a CSV file to generate predictions for multiple Bitcoin records simultaneously.

The downloaded output will contain:

- Original feature values
- Predicted Market Direction
- Prediction Confidence (%)
""")

# ===================================================
# MODEL INFORMATION
# ===================================================

st.divider()

st.header("🤖 Model Information")

col1, col2 = st.columns(2)

with col1:

    st.markdown("""
### 🌳 Random Forest

**Algorithm Type**

Ensemble Learning (Decision Trees)

**Purpose**

Primary prediction model used for Bitcoin price direction forecasting.

**Advantages**

- Captures complex market patterns
- Reduces overfitting through ensemble learning
- Handles non-linear relationships
- Performs well with noisy financial data
""")

with col2:

    st.markdown("""
### 📈 Logistic Regression

**Algorithm Type**

Linear Classification

**Purpose**

Baseline model used for comparison.

**Advantages**

- Fast prediction
- Easy to interpret
- Computationally efficient
- Strong baseline classifier
""")

# ===================================================
# FEATURE DESCRIPTION
# ===================================================

st.divider()

st.header("📚 Feature Categories")

feature_df = pd.DataFrame({

    "Category": [
        "Returns",
        "Moving Average",
        "Volatility",
        "Price Position",
        "Volume",
        "Market Timing",
        "Trend"
    ],

    "Features": [
        "1,2,3,5 & 10 Minute Returns",
        "5 & 20 Minute Moving Average",
        "5 & 20 Minute Volatility",
        "Price vs Moving Average",
        "Trading Volume Change",
        "Hour & Day of Week",
        "Previous Candle Direction"
    ],

    "Purpose": [
        "Measure recent price momentum",
        "Identify short and long-term trend",
        "Measure market fluctuations",
        "Compare current price with trend",
        "Capture trading activity",
        "Capture time-based behaviour",
        "Capture previous market sentiment"
    ]

})

st.dataframe(
    feature_df,
    use_container_width=True,
    hide_index=True
)

# ===================================================
# MODEL PERFORMANCE SUMMARY
# ===================================================

st.divider()

st.header("📊 Model Performance Summary")

performance = pd.DataFrame({

    "Model": [
        "Random Forest",
        "Logistic Regression"
    ],

    "ROC-AUC": [
        "55.8%",
        "54.5%"
    ],

    "Purpose": [
        "Primary Model",
        "Baseline Model"
    ]

})

st.dataframe(
    performance,
    use_container_width=True,
    hide_index=True
)

# ===================================================
# DISCLAIMER
# ===================================================

st.divider()

st.warning("""
### ⚠ Disclaimer

This application has been developed as an **end-to-end Data Analytics and Machine Learning portfolio project**.

Predictions are generated using machine learning models trained on historical Bitcoin market data.

The application is intended **only for educational and demonstration purposes**.

**It should not be considered financial or investment advice.**
""")

# ===================================================
# FOOTER
# ===================================================

st.divider()

st.caption("""
### Developed by Anurag

End-to-End Bitcoin Market Analytics & Machine Learning Project

**Technology Stack**

Snowflake • Databricks • Python • Power BI • Streamlit • Scikit-learn • Plotly
""")