import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from sqlalchemy import create_engine
from datetime import datetime
import time

# --- PostgreSQL Connection ---
engine = create_engine('postgresql://postgres:@localhost:5432/sales_dashboard')

# --- Streamlit Config ---
st.set_page_config(page_title="Live Sales Dashboard", layout="wide")
st.title("📊 Real-Time Sales Dashboard")
st.write("⏱️ Auto-refreshes every 60 seconds. Click the button below to manually refresh.")

# --- Handle Manual Refresh ---
if 'last_refresh' not in st.session_state:
    st.session_state['last_refresh'] = datetime.now()

if st.button("🔄 Manual Refresh Now"):
    st.session_state['last_refresh'] = datetime.now()

st.caption(f"Last refreshed: {st.session_state['last_refresh'].strftime('%Y-%m-%d %H:%M:%S')}")

# --- Load Data ---
@st.cache_data(ttl=60)
def load_data():
    query = "SELECT * FROM sales_data ORDER BY sales_time DESC LIMIT 100;"
    df = pd.read_sql(query, engine)
    return df

# ---ANALYTICS FUNCTIONS ---
def calculate_analytics(df):
    """calculate key business metrics"""
    total_sales = df['total_sales'].sum()
    avg_sales = df['total_sales'].mean()
    num_transactions = len(df)
    top_product = df.groupby('product')['total_sales'].sum().idxmax()
    top_region = df.groupby('region')['total_sales'].sum().idxmax()

    return {
        'total_sales': total_sales,
        'avg_sales': avg_sales,
        'num_transactions': num_transactions,
        'top_product': top_product,
        'top_region': top_region
    }

# --- CHART FUNCTIONS ---
def create_sales_by_product_chart(df):
    """Bar chart of sales by product"""
    sales_by_product = df.groupby('product')['total_sales'].sum().reset_index()
    fig = px.bar(sales_by_product, 
                 x='product', 
                 y='total_sales',
                 title='📊 Sales by Product',
                 labels={'total_sales': 'Total Sales (₹)', 'product': 'Product'},
                 color='total_sales',
                 color_continuous_scale='Blues')
    return fig

def create_sales_by_region_chart(df):
    """Pie chart of sales by region"""
    sales_by_region = df.groupby('region')['total_sales'].sum().reset_index()
    fig = px.pie(sales_by_region,
                 values='total_sales',
                 names='region',
                 title='🌍 Sales Distribution by Region')
    return fig

def create_sales_timeline(df):
    """Line chart showing cumulative sales over time"""
    df_sorted = df.sort_values('sales_time')
    df_sorted['cumulative_sales'] = df_sorted['total_sales'].cumsum()
    fig = px.line(df_sorted,
                  x='sales_time',
                  y='cumulative_sales',
                  title='📈 Cumulative Sales Over Time',
                  labels={'cumulative_sales': 'Cumulative Sales (₹)', 'sales_time': 'Time'},
                  markers=True)
    return fig

# --- ADVANCED ANALYTICS WITH SQL ---
def get_advanced_analytics_sql(engine):
    """Get advanced analytics using SQL queries"""
    
    # Query 1: Daily sales summary
    daily_sales_query = """
    SELECT 
        DATE(sales_time) as sale_date,
        COUNT(*) as total_orders,
        SUM(total_sales) as daily_revenue,
        AVG(total_sales) as avg_order_value
    FROM sales_data
    GROUP BY DATE(sales_time)
    ORDER BY sale_date DESC
    LIMIT 30;
    """
    daily_sales = pd.read_sql(daily_sales_query, engine)
    
    # Query 2: Product performance
    product_query = """
    SELECT 
        product,
        COUNT(*) as order_count,
        SUM(total_sales) as total_revenue,
        AVG(total_sales) as avg_price,
        SUM(quantity) as total_quantity
    FROM sales_data
    GROUP BY product
    ORDER BY total_revenue DESC;
    """
    product_perf = pd.read_sql(product_query, engine)
    
    # Query 3: Regional breakdown
    region_query = """
    SELECT 
        region,
        COUNT(*) as order_count,
        SUM(total_sales) as total_revenue,
        AVG(total_sales) as avg_order_value
    FROM sales_data
    GROUP BY region
    ORDER BY total_revenue DESC;
    """
    region_perf = pd.read_sql(region_query, engine)
    
    return daily_sales, product_perf, region_perf

#--- LOAD DATA ---
df = load_data()

# --- Display Recent Sales Data ---
st.subheader("Recent Sales Data")
st.dataframe(df, use_container_width=True)

# --- KPI METRICS ---
st.write("---")
st.subheader("📊 Key Performance Indicators")

analytics = calculate_analytics(df)

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("💰 Total Sales", f"₹{analytics['total_sales']:,.2f}")
with col2:
    st.metric("📈 Avg Order Value", f"₹{analytics['avg_sales']:,.2f}")
with col3:
    st.metric("📦 Total Orders", analytics['num_transactions'])

col4, col5 = st.columns(2)
with col4:
    st.metric("⭐ Top Product", analytics['top_product'])
with col5:
    st.metric("🌍 Top Region", analytics['top_region'])

# --- CHARTS ---
st.write("---")
st.subheader("📊 Sales Analytics Charts")

col1, col2 = st.columns(2)
with col1:
    st.plotly_chart(create_sales_by_product_chart(df), use_container_width=True)
with col2:
    st.plotly_chart(create_sales_by_region_chart(df), use_container_width=True)

st.plotly_chart(create_sales_timeline(df), use_container_width=True)

# --- ADVANCED ANALYTICS ---
st.write("---")
st.subheader("🔍 Advanced Analytics")

daily_sales, product_perf, region_perf = get_advanced_analytics_sql(engine)

tab1, tab2, tab3 = st.tabs(["Daily Sales Summary", "Product Performance", "Region Performance"])

with tab1:
    st.write("**Daily Sales Breakdown**")
    st.dataframe(daily_sales, use_container_width=True)
    if len(daily_sales) > 0:
        avg_daily = daily_sales['daily_revenue'].mean()
        st.metric("📊 Avg Daily Revenue", f"₹{avg_daily:,.2f}")

with tab2:
    st.write("**Product Performance Metrics**")
    st.dataframe(product_perf, use_container_width=True)
    if len(product_perf) > 0:
        best_product = product_perf.iloc[0]
        st.success(f"⭐ Best Product: **{best_product['product']}** - ₹{best_product['total_revenue']:,.2f}")

with tab3:
    st.write("**Regional Performance Metrics**")
    st.dataframe(region_perf, use_container_width=True)
    if len(region_perf) > 0:
        best_region = region_perf.iloc[0]
        st.success(f"🏆 Top Region: **{best_region['region']}** - ₹{best_region['total_revenue']:,.2f}")

# --- Auto Refresh (every 60 seconds) ---
time.sleep(60)
st.rerun()  # Use st.rerun() instead of st.experimental_rerun()
