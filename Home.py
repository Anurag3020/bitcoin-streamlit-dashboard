import streamlit as st

# ===================================================
# PAGE CONFIG
# ===================================================

st.set_page_config(
    page_title="Bitcoin Market Analytics",
    page_icon="₿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ===================================================
# HERO SECTION
# ===================================================

st.title("₿ Bitcoin Market Analytics Platform")

st.markdown("""
### End-to-End Data Analytics & Machine Learning Project

This application demonstrates a complete analytics workflow for Bitcoin market analysis,
from **data warehousing** and **exploratory analysis** to **machine learning prediction**
and **interactive visualization**.

Use the navigation menu on the left to explore each module.
""")

st.divider()

# ===================================================
# PROJECT OVERVIEW
# ===================================================

st.header("📌 Project Overview")

col1, col2 = st.columns(2)

with col1:

    st.info("""
### 🎯 Objective

Develop an end-to-end analytics solution capable of:

- Cleaning and transforming Bitcoin data
- Performing exploratory data analysis
- Building predictive machine learning models
- Creating interactive dashboards
- Deploying the solution using Streamlit
""")

with col2:

    st.success("""
### 📊 Dataset

The project uses historical Bitcoin market data containing:

- Open Price
- High Price
- Low Price
- Close Price
- Trading Volume
- Time-based Features
- Engineered Technical Indicators
""")

st.divider()

# ===================================================
# TECHNOLOGY STACK
# ===================================================

st.header("🛠 Technology Stack")

c1, c2, c3, c4, c5, c6 = st.columns(6)

with c1:
    st.metric("❄ Snowflake", "SQL")

with c2:
    st.metric("⚡ Databricks", "EDA")

with c3:
    st.metric("🐍 Python", "ML")

with c4:
    st.metric("📊 Power BI", "Dashboard")

with c5:
    st.metric("🌐 Streamlit", "App")

with c6:
    st.metric("🤖 Scikit-learn", "Models")

st.divider()

# ===================================================
# PROJECT WORKFLOW
# ===================================================

st.header("🔄 Project Workflow")

st.markdown("""

Bitcoin Dataset
│
▼
Snowflake
(SQL Data Cleaning & Warehousing)
│
▼
Databricks
(EDA • Feature Engineering • Machine Learning)
│
▼
Power BI
(Business Dashboard)
│
▼
Streamlit
(Web Application)
""")

st.divider()

# ===================================================
# APPLICATION MODULES
# ===================================================

st.header("📂 Application Modules")

col1, col2 = st.columns(2)

with col1:

    st.success("""
### 📊 Dashboard

Interactive Power BI dashboard showing:

- KPI Summary
- Market Trends
- Volume Analysis
- Price Analysis
""")

    st.info("""
### 📈 Python EDA

Explore:

- Correlation Analysis
- Feature Importance
- Market Behaviour
- Statistical Insights
""")

with col2:

    st.warning("""
### 🤖 Prediction

Predict Bitcoin market direction using:

- Random Forest
- Logistic Regression
- Batch CSV Prediction
""")

    st.info("""
### ⚙ Machine Learning

Includes:

- Feature Engineering
- Model Evaluation
- ROC Curve
- Confusion Matrix
""")

st.divider()

# ===================================================
# HOW TO USE
# ===================================================

st.header("🚀 How to Use")

st.markdown("""
1. Open **Dashboard** to explore market insights.
2. Visit **Python EDA** for detailed analytical visualizations.
3. Use **Prediction** to forecast Bitcoin market direction.
4. Upload a CSV file for batch prediction.
""")

st.divider()

# ===================================================
# FOOTER
# ===================================================

st.caption("""
Developed by **Anurag**

End-to-End Bitcoin Market Analytics & Machine Learning Project

**Technology Stack:** Snowflake • Databricks • Python • Power BI • Streamlit • Scikit-learn • Plotly
""")