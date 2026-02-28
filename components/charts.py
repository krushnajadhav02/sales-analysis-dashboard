import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

def render_charts(df: pd.DataFrame):
     
    st.subheader("📊 Sales and Profit Analytics")
    
    # Grid layout
    col1, col2 = st.columns(2)
    
    with col1:
        # Monthly trend chart
        st.markdown("**Monthly Sales Trend**")
        df_monthly = df.groupby('YearMonth')['Sales'].sum().reset_index()
        fig_trend = px.line(df_monthly, x='YearMonth', y='Sales', markers=True, 
                            title='Monthly Sales Pattern',
                            labels={'YearMonth': 'Month', 'Sales': 'Total Sales ($)'},
                            template='plotly_white')
        fig_trend.update_layout(xaxis_tickangle=-45)
        st.plotly_chart(fig_trend, use_container_width=True)

    with col2:
        # Top 10 products
        st.markdown("**Top 10 Products by Sales**")
        df_top_10 = df.groupby('Product Name')['Sales'].sum().nlargest(10).reset_index()
        fig_top10 = px.bar(df_top_10, x='Sales', y='Product Name', orientation='h', 
                           title='Top Selling Products',
                           color='Sales', color_continuous_scale='Blues')
        fig_top10.update_layout(yaxis={'categoryorder':'total ascending'})
        st.plotly_chart(fig_top10, use_container_width=True)

    st.markdown("---")
    
    col3, col4 = st.columns(2)
    
    with col3:
        # Region/Category Analysis
        st.markdown("**Sales by Region and Category**")
        df_sunburst = df.groupby(['Region', 'Category'])['Sales'].sum().reset_index()
        fig_sunburst = px.sunburst(df_sunburst, path=['Region', 'Category'], values='Sales',
                                   title='Regional Category Distribution',
                                   color='Sales', color_continuous_scale='Viridis')
        st.plotly_chart(fig_sunburst, use_container_width=True)

    with col4:
        # Profit heatmap
        st.markdown("**Profit Margin Heatmap (Region vs Category)**")
        heatmap_data = df.pivot_table(index='Region', columns='Category', values='Profit', aggfunc='sum')
        fig_heatmap = px.imshow(heatmap_data, text_auto=True, aspect="auto",
                                title='Total Profit Heatmap',
                                color_continuous_scale='RdYlGn', 
                                labels=dict(x="Category", y="Region", color="Profit ($)"))
        st.plotly_chart(fig_heatmap, use_container_width=True)
