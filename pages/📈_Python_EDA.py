import streamlit as st
from PIL import Image
from pathlib import Path

# -------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------

st.set_page_config(
    page_title="Python EDA",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Exploratory Data Analysis (Python)")

st.markdown("""
This page presents the exploratory data analysis performed using **Python,
Pandas, Matplotlib, and Seaborn** before machine learning model development.
""")

st.info("""
### 🔍 Key Insights

- Bitcoin experienced strong long-term price growth from 2017–2021.
- Market volatility increased significantly during major bull runs.
- Most minute returns remained close to zero.
- Recent returns and moving averages were among the most important features for prediction.
""")

IMAGE_DIR = Path(__file__).resolve().parent.parent / "images"

# -------------------------------------------------
# IMAGE FUNCTION
# -------------------------------------------------

def show_image(filename, caption):
    image = Image.open(IMAGE_DIR / filename)
    st.image(image, use_container_width=True)
    st.caption(caption)

# =================================================
# MARKET ANALYSIS
# =================================================

st.divider()
st.header("📈 Market Analysis")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Bitcoin Price Trend")
    show_image(
        "btc_price_trend.png",
        "Historical Bitcoin price movement between 2017 and 2021."
    )

with col2:
    st.subheader("Price Distribution")
    show_image(
        "btc_price_distribution.png",
        "Distribution of Bitcoin closing prices across different years."
    )

# =================================================
# RISK ANALYSIS
# =================================================

st.divider()
st.header("📉 Risk Analysis")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Return Distribution")
    show_image(
        "btc_returns.png",
        "Distribution of minute-level percentage returns."
    )

with col2:
    st.subheader("Volatility Analysis")
    show_image(
        "btc_volatility.png",
        "Variation in Bitcoin price volatility over time."
    )

# =================================================
# TRADING ANALYSIS
# =================================================

st.divider()
st.header("📊 Trading Behaviour")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Volume Analysis")
    show_image(
        "btc_volume_analysis.png",
        "Trading volume trends throughout the dataset."
    )

with col2:
    st.subheader("Market Patterns")
    show_image(
        "btc_patterns.png",
        "Visual patterns observed during exploratory analysis."
    )

# =================================================
# MACHINE LEARNING
# =================================================

st.divider()

with st.expander("🤖 Machine Learning Evaluation", expanded=False):

    st.subheader("Feature Importance")
    show_image(
        "btc_feature_importance.png",
        "Most influential features used by the Random Forest model."
    )

    st.subheader("Confusion Matrix")
    show_image(
        "btc_confusion_matrices.png",
        "Comparison between actual and predicted market direction."
    )

    st.subheader("ROC Curve")
    show_image(
        "btc_roc_curve.png",
        "Receiver Operating Characteristic (ROC) Curve for model evaluation."
    )

# =================================================
# FOOTER
# =================================================

st.divider()

st.caption(
    "Exploratory Data Analysis performed using Python, Pandas, Matplotlib, and Seaborn."
)