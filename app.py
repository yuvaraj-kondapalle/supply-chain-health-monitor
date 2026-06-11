import streamlit as st
import plotly.express as px
import pandas as pd
from data.load_data import load_data
from models.kpis import compute_kpis

# Page config
st.set_page_config(page_title="Supply Chain Health Monitor", layout="wide")

# Load data
@st.cache_data
def get_data():
    return load_data()

df = get_data()
kpis = compute_kpis(df)

# Title
st.title("Supply Chain Health Monitor")
st.markdown("Interactive dashboard tracking supply chain performance across delivery, sales, and profitability.")

# Sidebar filters
st.sidebar.header("Filters")
regions = st.sidebar.multiselect("Region", options=df['order_region'].unique(), default=df['order_region'].unique())
segments = st.sidebar.multiselect("Customer Segment", options=df['customer_segment'].unique(), default=df['customer_segment'].unique())

# Filter data
filtered_df = df[
    (df['order_region'].isin(regions)) &
    (df['customer_segment'].isin(segments))
]

# Recompute KPIs on filtered data
filtered_kpis = compute_kpis(filtered_df)

# Row 1 - KPI metrics
st.subheader("Key Performance Indicators")
col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("On-Time Delivery Rate", f"{filtered_kpis['on_time_delivery_rate']}%")
col2.metric("Avg Shipping Delay", f"{filtered_kpis['avg_shipping_delay']} days")
col3.metric("Total Sales", f"${filtered_kpis['total_sales']:,.0f}")
col4.metric("Total Profit", f"${filtered_kpis['total_profit']:,.0f}")
col5.metric("Profit Margin", f"{filtered_kpis['profit_margin']}%")

st.divider()

# Row 2 - Delivery status and Sales by region
col6, col7 = st.columns(2)

with col6:
    st.subheader("Delivery Status Breakdown")
    delivery_df = filtered_df.groupby('delivery_status').size().reset_index(name='count')
    fig1 = px.pie(delivery_df, names='delivery_status', values='count')
    st.plotly_chart(fig1, use_container_width=True)

with col7:
    st.subheader("Sales by Region")
    region_df = filtered_df.groupby('order_region')['sales'].sum().reset_index()
    fig2 = px.bar(region_df, x='order_region', y='sales', color='order_region')
    st.plotly_chart(fig2, use_container_width=True)

st.divider()

# Row 3 - Profit by category and shipping delay distribution
col8, col9 = st.columns(2)

with col8:
    st.subheader("Profit by Category")
    category_df = filtered_df.groupby('category_name')['profit'].sum().reset_index()
    category_df = category_df.sort_values('profit', ascending=False).head(10)
    fig3 = px.bar(category_df, x='profit', y='category_name', orientation='h')
    st.plotly_chart(fig3, use_container_width=True)
