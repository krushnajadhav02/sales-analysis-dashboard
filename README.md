# 📊 Sales Analysis Dashboard

A portfolio-ready, production-quality Sales Analysis Dashboard built using Python, Streamlit, Pandas, and Plotly. This interactive application provides comprehensive business analytics, KPI tracking, and sales forecasting capabilities.

## 🌟 Features
- **Interactive KPI Cards:** Instantly view Total Sales, Total Profits, Profit Margins, and Total Orders.
- **Dynamic Filtering:** Multi-select filtering system by Date Range, Region, and Category.
- **Advanced Visualizations (Plotly):**
  - Monthly Sales Trend 📈
  - Top 10 Products by Sales 🏆
  - Regional & Category Distribution (Sunburst Chart) ☀️
  - Profit Margin Heatmap 🔥
- **Time-Series Forecasting:** Built-in Holt-Winters Exponential Smoothing model to predict future sales trends. 🔮
- **Data Exporting:** Instantly download the filtered dataset to CSV.
- **Auto Data Generation:** Automatically generates a realistic 2,000-row synthetic retail dataset with seasonality, inflation, and regional variation upon first run.

## 📁 Project Structure
```text
SalesDashboard/
│
├── app.py                     # Main Streamlit application entry point
├── requirements.txt           # Python dependencies
├── README.md                  # Project Documentation
│
├── assets/
│   └── style.css              # Custom UI styling (Glassmorphism & Clean UI Design)
│
├── data/
│   └── retail_sales.csv       # 2000-row synthetic dataset (Auto-generates if missing)
│
├── components/
│   ├── __init__.py            
│   ├── kpis.py                # Top-level KPI rendering logic
│   ├── charts.py              # Plotly chart generation 
│   └── forecasting.py         # Statsmodels forecasting module
│
└── utils/
    ├── __init__.py
    └── data_generator.py      # Script to generate realistic retail data with trends
```

## 🚀 Getting Started

### 1. Prerequisites
Ensure you have Python 3.8+ installed. 

### 2. Installation
Navigate to the project directory and install the required packages:

```bash
cd SalesDashboard
pip install -r requirements.txt
```

### 3. Run the Application
Execute the following command to start the Streamlit server:

```bash
streamlit run app.py
```

The application will automatically generate the `data/retail_sales.csv` on the very first run natively and display the dashboard in your default web browser.

## 🛠 Tech Stack
-   **Frontend:** Streamlit, Custom CSS
-   **Data Processing:** Python, Pandas, NumPy
-   **Data Visualization:** Plotly
-   **Machine Learning/Forecasting:** Statsmodels (Holt-Winters Smoothing)

## 💡 Production Considerations applied:
- **@st.cache_data** heavily applied for performant data loading.
- Clean and modular coding structure (separating UI components from backend logic).
- Automatic error handling inside models and filtering components.
"# sales-analysis-dashboard" 
