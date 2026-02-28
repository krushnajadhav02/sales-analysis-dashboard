import streamlit as st
import pandas as pd

def render_kpis(df: pd.DataFrame, full_data: pd.DataFrame):
     
    total_sales = df['Sales'].sum()
    total_profit = df['Profit'].sum()
    total_orders = df['Order ID'].nunique()
    profit_margin = (total_profit / total_sales) * 100 if total_sales > 0 else 0
     
     # Calculate percentage change based on historical total limits or simply mock a previous period for visual effect
    q1, q2, q3, q4 = st.columns(4)
     
    with q1:
        st.metric(
             label="💰 Total Sales", 
             value=f"${total_sales:,.2f}", 
             delta=f"{(total_sales/full_data['Sales'].sum()*100):.1f}% of complete dataset"
         )
         
    with q2:
        st.metric(
             label="💎 Total Profit", 
             value=f"${total_profit:,.2f}", 
             delta=f"{(total_profit/full_data['Profit'].sum()*100):.1f}% of total"
         )
         
    with q3:
        st.metric(
             label="📈 Profit Margin", 
             value=f"{profit_margin:,.2f}%",
             delta="Average Margin"
         )
         
    with q4:
        st.metric(
             label="📦 Total Orders", 
             value=f"{total_orders:,}",
             delta=f"{total_orders}"
         )
