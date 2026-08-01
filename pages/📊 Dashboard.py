import streamlit as st
from pathlib import Path

# ===================================================
# PAGE CONFIG
# ===================================================

st.set_page_config(
    page_title="Bitcoin Dashboard",
    page_icon="📊",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent.parent
IMAGE_DIR = BASE_DIR / "images"

# ===================================================
# HEADER
# ===================================================

st.title("📊 Bitcoin Market Intelligence Dashboard")

st.markdown("""
This dashboard presents interactive business intelligence reports developed in
**Microsoft Power BI** using historical Bitcoin market data.

The report includes market trends, price analysis, trading volume,
technical indicators and business insights.
""")

st.divider()

# ===================================================
# PAGE SELECTOR
# ===================================================

pages = {
    "📈 Executive Overview": "bitcoin_page-0001.jpg",
    "💰 Market Performance": "bitcoin_page-0002.jpg",
    "📊 Technical Analysis": "bitcoin_page-0003.jpg",
    "📉 Business Insights": "bitcoin_page-0004.jpg",
}

selected_page = st.selectbox(
    "📑 Select Dashboard Page",
    list(pages.keys())
)

st.divider()

# ===================================================
# DISPLAY PAGE
# ===================================================

st.image(
    IMAGE_DIR / pages[selected_page],
    use_container_width=True
)

# ===================================================
# DASHBOARD FEATURES
# ===================================================

st.divider()

st.header("📌 Dashboard Highlights")

col1, col2 = st.columns(2)

with col1:

    st.markdown("""
### 📊 Business Intelligence

- Executive KPI Cards
- Historical Bitcoin Analysis
- Price Trend Monitoring
- Volume Analysis
- Technical Indicators
""")

with col2:

    st.markdown("""
### 🛠 Technologies Used

- Microsoft Power BI
- Power Query
- DAX Measures
- Data Modeling
- Interactive Visualizations
- Business Intelligence Reporting
""")

# ===================================================
# PROJECT SUMMARY
# ===================================================

st.divider()

st.success("""
### 📖 Project Summary

This Power BI dashboard was developed as part of an end-to-end
Bitcoin Market Analytics project.

It transforms raw historical Bitcoin market data into meaningful
business insights through interactive visualizations,
performance indicators and analytical reporting.
""")

# ===================================================
# FOOTER
# ===================================================

st.divider()

st.caption("""
Developed by **Anurag**

End-to-End Bitcoin Market Analytics Project

**Technology Stack:** Snowflake • Databricks • Python • Power BI • Streamlit
""")