import streamlit as st
import pandas as pd
import os
from utils.data_generator import generate_retail_dataset

# Set page configuration
st.set_page_config(
    page_title="Sales Analysis Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for styling
def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

# Try to load CSS if exists
try:
    local_css("assets/style.css")
except FileNotFoundError:
    pass # Will create inline styles if external file missing


# Data Loading with Caching
@st.cache_data
def load_data():
    data_path = "data/retail_sales.csv"
    if not os.path.exists(data_path):
        with st.spinner('Generating realistic synthetic dataset (2000 rows)...'):
            # Generate dataset dynamically on first run
            df = generate_retail_dataset("data/retail_sales.csv", num_rows=2000)
    else:
        df = pd.read_csv(data_path)
    
    # Process dates
    df['Date'] = pd.to_datetime(df['Date'])
    df['YearMonth'] = df['Date'].dt.to_period('M').astype(str)
    return df

try:
    df = load_data()
except Exception as e:
    st.error(f"Failed to load or generate data: {e}")
    st.stop()

# --- SIDEBAR FILTERS ---
st.sidebar.title("📊 Filter Dashboard")
st.sidebar.markdown("Use these filters to narrow down the data.")

# Date filter
min_date = df['Date'].min()
max_date = df['Date'].max()

try:
    start_date, end_date = st.sidebar.date_input("Date Range", [min_date, max_date])
    start_date = pd.to_datetime(start_date)
    end_date = pd.to_datetime(end_date)
except Exception as e:
    # Handle single date selection during change
    st.sidebar.warning("Please select an end date.")
    start_date = min_date
    end_date = max_date

# Region filter
regions = ["All"] + list(df['Region'].unique())
selected_region = st.sidebar.selectbox("Select Region", regions)

# Category filter
categories = ["All"] + list(df['Category'].unique())
selected_category = st.sidebar.selectbox("Select Category", categories)

# Apply filters
filtered_df = df[(df['Date'] >= start_date) & (df['Date'] <= end_date)]
if selected_region != "All":
    filtered_df = filtered_df[filtered_df['Region'] == selected_region]
if selected_category != "All":
    filtered_df = filtered_df[filtered_df['Category'] == selected_category]


# --- MAIN DASHBOARD ---
st.title("Sales Analysis Dashboard 📈")
st.markdown("A portfolio-ready, interactive dashboard built with Python, Pandas, Streamlit, and Plotly.")

# Export Data Section (in sidebar)
st.sidebar.markdown("---")
st.sidebar.subheader("Export Data")
csv_data = filtered_df.to_csv(index=False).encode('utf-8')
st.sidebar.download_button(
    label="Download Filtered Data (CSV)",
    data=csv_data,
    file_name='filtered_sales_data.csv',
    mime='text/csv'
)

if filtered_df.empty:
    st.warning("No data available for the selected filters.")
    st.stop()

# --- KPIs ---
from components.kpis import render_kpis
render_kpis(filtered_df, df)

st.markdown("---")

# --- CHARTS ---
from components.charts import render_charts
render_charts(filtered_df)

st.markdown("---")

# --- FORECASTING MODULE ---
from components.forecasting import render_forecast
st.header("🔮 Sales Forecasting")
render_forecast(df)

