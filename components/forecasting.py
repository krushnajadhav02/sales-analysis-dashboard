import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from statsmodels.tsa.holtwinters import ExponentialSmoothing

def render_forecast(df: pd.DataFrame):
     
    st.markdown("Use historical monthly sales data to forecast future trends.")
    
    # Process data to monthly frequency
    monthly_sales = df.groupby('YearMonth')['Sales'].sum().reset_index()
    monthly_sales['Date'] = pd.to_datetime(monthly_sales['YearMonth'].astype(str))
    monthly_sales = monthly_sales.sort_values('Date')
    
    # Needs at least 12 periods for a solid forecast, but we'll try with what we have
    if len(monthly_sales) < 6:
        st.warning("Not enough data points for reliable forecasting.")
        return
        
    ts_data = monthly_sales['Sales'].values
    
    # Fit Holt-Winters Model
    try:
        # Assuming yearly seasonality, trend is additive
        hw_model = ExponentialSmoothing(
            ts_data, 
            trend='add', 
            seasonal='add', 
            seasonal_periods=min(12, len(ts_data) // 2)
        )
        fitted_model = hw_model.fit()
        
        # Forecast length
        forecast_periods = st.slider("Select Forecast Horizon (Months):", 1, 12, 6)
        
        forecast = fitted_model.forecast(forecast_periods)
        
        # Build forecast dates
        last_date = monthly_sales['Date'].iloc[-1]
        forecast_dates = [last_date + pd.DateOffset(months=i) for i in range(1, forecast_periods + 1)]
        
        # Plotly chart
        fig = go.Figure()
        
        # Actual Sales
        fig.add_trace(go.Scatter(
            x=monthly_sales['Date'], 
            y=monthly_sales['Sales'], 
            mode='lines+markers', 
            name='Historical Sales',
            line=dict(color='blue')
        ))
        
        # Forecasted Sales
        fig.add_trace(go.Scatter(
            x=forecast_dates, 
            y=forecast, 
            mode='lines+markers', 
            name='Forecast',
            line=dict(color='orange', dash='dash')
        ))
        
        fig.update_layout(
            title='Sales Forecast with Holt-Winters Exponential Smoothing',
            xaxis_title='Date',
            yaxis_title='Sales ($)',
            template='plotly_white'
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
    except Exception as e:
        st.error(f"Forecasting model failed to run: {str(e)}")
        st.info("Try selecting a wider date range to provide more historical data.")
