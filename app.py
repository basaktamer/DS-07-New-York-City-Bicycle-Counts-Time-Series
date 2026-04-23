import streamlit as st
import pandas as pd
import statsmodels.api as sm
from statsmodels.tsa.statespace.sarimax import SARIMAX
import plotly.graph_objects as go

# 1. Page Configuration
st.set_page_config(page_title="NYC Bicycle Traffic Forecast", layout="wide")
st.title("🚲 NYC East River Bridge Bicycle Counts")
st.markdown("This app forecasts daily bicycle traffic using a SARIMAX model optimized for cloud performance.")

# 2. Data Loading & Resampling
@st.cache_data
def load_data():
    df = pd.read_csv('fremont-bridge.csv') 
    
    # Standardize the Date column
    date_col = 'Date' if 'Date' in df.columns else 'date'
    df[date_col] = pd.to_datetime(df[date_col])
    df.set_index(date_col, inplace=True)
    
    # Standardize the Total column
    if 'Total' not in df.columns:
        df['Total'] = df.select_dtypes(include=['number']).sum(axis=1)
    
    # Resample to Daily
    df_daily = df['Total'].resample('D').sum()
    return df_daily

try:
    data = load_data()
    
    # 3. Sidebar
    st.sidebar.header("Forecast Settings")
    days_to_predict = st.sidebar.slider("Days to Forecast", 1, 30, 14)
    # Fixed the broken string here:
    st.sidebar.info("Model: SARIMAX(1,1,1)x(1,1,1,7)")

    # 4. Model Training
    with st.spinner('Calculating forecast...'):
        model = SARIMAX(data, 
                        order=(1, 1, 1), 
                        seasonal_order=(1, 1, 1, 7),
                        enforce_stationarity=False,
                        enforce_invertibility=False)
        results = model.fit(disp=False)

    # 5. Forecasting
    forecast = results.get_forecast(steps=days_to_predict)
    forecast_df = forecast.summary_frame()

    # 6. Visualization
    fig = go.Figure()

    # Past Data
    fig.add_trace(go.Scatter(x=data.index[-90:], y=data[-90:], 
                             mode='lines', name='Past Counts'))

    # Forecasted Data
    fig.add_trace(go.Scatter(x=forecast_df.index, y=forecast_df['mean'], 
                             mode='lines', name='Forecast', line=dict(color='red', width=3)))

    # Confidence Interval
    fig.add_trace(go.Scatter(x=forecast_df.index, y=forecast_df['mean_ci_upper'],
                             fill=None, mode='lines', line_color='rgba(255,0,0,0)',
                             showlegend=False))
    fig.add_trace(go.Scatter(x=forecast_df.index, y=forecast_df['mean_ci_lower'],
                             fill='tonexty', mode='lines', line_color='rgba(255,0,0,0)',
                             fillcolor='rgba(255,0,0,0.1)', name='95% Confidence Interval'))

    fig.update_layout(
        title=f"Bicycle Traffic Prediction for {days_to_predict} Days",
        xaxis_title="Date",
        yaxis_title="Total Count",
        hovermode="x unified",
        template="plotly_white"
    )
    
    st.plotly_chart(fig, use_container_width=True)

    # 7. Metrics
    c1, c2, c3 = st.columns(3)
    c1.metric("Current Average", f"{int(data[-30:].mean()):,}")
    c2.metric("Predicted Peak", f"{int(forecast_df['mean'].max()):,}")
    c3.metric("Predicted Average", f"{int(forecast_df['mean'].mean()):,}")

except Exception as e:
    st.error(f"Configuration Error: {e}")