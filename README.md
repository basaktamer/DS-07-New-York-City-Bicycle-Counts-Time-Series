---
title: NYC Bicycle Traffic Time Series
emoji: 🚲
colorFrom: blue
colorTo: green
sdk: streamlit
sdk_version: 1.31.0
app_file: app.py
pinned: false
license: mit
---

# 🚲 NYC Bridge Bicycle Traffic: Time Series Forecasting

### 📊 Project Overview
This project develops a high-precision forecasting engine to predict hourly bicycle traffic across NYC's major bridges. By analyzing over **45,000 observations**, the model captures the unique "heartbeat" of urban mobility, specifically identifying the bimodal commuter patterns essential for city planning.

### 🧠 The Challenge
Predicting urban bicycle traffic is complex due to:
- **Strong Seasonality:** Hourly, daily, and weekly cycles.
- **High Volatility:** Sudden changes due to weather or time of day.
- **Data Volume:** Handling large datasets on constrained local hardware.

### 🛠️ Technical Stack & Methodology
- **Algorithm:** SARIMAX (Seasonal AutoRegressive Integrated Moving Average with Exogenous factors)
- **Configuration:** `(1, 1, 1)(1, 1, 1)₂₄`
- **Optimization:** Utilized **Powell's Method** for efficient cloud computation and memory management.
- **Diagnostic Tools:** AIC (Akaike Information Criterion), ACF/PACF plots, and Seasonal Decomposition.
- **Deployment:** Streamlit dashboard hosted on Hugging Face Spaces.

### 📈 Key Insights
1. **Commuter Cycles:** The model successfully identified peak "spikes" at 8:00 AM and 5:00 PM, confirming the bimodal nature of bridge traffic.
2. **Predictive Accuracy:** By incorporating a 24-hour seasonal lag, the model significantly outperformed baseline AR models, reducing the AIC and providing realistic "wavy" forecasts rather than flat-line trends.
3. **Urban Planning Value:** Insights allow for "Midday Lull" scheduling—optimizing bridge maintenance between 11:00 AM and 2:00 PM to minimize disruption.

### 🚀 How to Run Locally
1. Clone the repo: `git clone https://github.com/yourusername/nyc-bicycle-forecaster`
2. Install dependencies: `pip install -r requirements.txt`
3. Launch the app: `streamlit run app.py`

---
**Developed by:** [Basak Tamer]
*Transitioning Professional | Applied Data Science *