import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from datetime import datetime, timedelta
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Set page configuration
st.set_page_config(
    page_title="Blinkit Data Analysis",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #FF6B00;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #FF6B00;
    }
    .section-header {
        color: #FF6B00;
        border-bottom: 2px solid #FF6B00;
        padding-bottom: 0.5rem;
        margin-top: 2rem;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    """Load and preprocess the data"""
    try:
        df = pd.read_csv('blinkit_data.csv')
        df['order_date'] = pd.to_datetime(df['order_date'])
        return df
    except FileNotFoundError:
        st.error("Data file not found. Please run blinkit_data_generator.py first.")
        return None

def main():
    # Header
    st.markdown('<h1 class="main-header">🛒 Blinkit Data Analysis Dashboard</h1>', unsafe_allow_html=True)
    
    # Load data
    df = load_data()
    
    if df is None:
        return
    
    # Sidebar
    st.sidebar.title("🔍 Filters")
    
    # Date range filter
    min_date = df['order_date'].min().date()
    max_date = df['order_date'].max().date()
    
    date_range = st.sidebar.date_input(
        "Select Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )
    
    if len(date_range) == 2:
        start_date, end_date = date_range
        df = df[(df['order_date'].dt.date >= start_date) & (df['order_date'].dt.date <= end_date)]
    
    # Category filter
    categories = st.sidebar.multiselect(
        "Select Categories",
        options=df['category'].unique(),
        default=df['category'].unique()
    )
    df = df[df['category'].isin(categories)]
    
    # City filter
    cities = st.sidebar.multiselect(
        "Select Cities",
        options=df['customer_city'].unique(),
        default=df['customer_city'].unique()
    )
    df = df[df['customer_city'].isin(cities)]
    
    # Main content
    if df.empty:
        st.warning("No data available for the selected filters.")
        return
    
    # Key Metrics
    st.markdown('<h2 class="section-header">📊 Key Performance Indicators</h2>', unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        total_orders = len(df)
        st.metric("Total Orders", f"{total_orders:,}")
    
    with col2:
        total_revenue = df['total_amount'].sum()
        st.metric("Total Revenue", f"₹{total_revenue:,.2f}")
    
    with col3:
        avg_order_value = df['total_amount'].mean()
        st.metric("Average Order Value", f"₹{avg_order_value:.2f}")
    
    with col4:
        avg_delivery_time = df['delivery_time'].mean()
        st.metric("Avg Delivery Time", f"{avg_delivery_time:.1f} min")
    
    # Revenue and Orders Trends
    st.markdown('<h2 class="section-header">📈 Sales Trends</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Daily revenue trend
        daily_revenue = df.groupby(df['order_date'].dt.date)['total_amount'].sum().reset_index()
        fig = px.line(daily_revenue, x='order_date', y='total_amount', 
                     title='Daily Revenue Trend',
                     labels={'order_date': 'Date', 'total_amount': 'Revenue (₹)'})
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Orders by day of week
        df['day_of_week'] = df['order_date'].dt.day_name()
        daily_orders = df['day_of_week'].value_counts().reindex([
            'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'
        ])
        fig = px.bar(x=daily_orders.index, y=daily_orders.values,
                    title='Orders by Day of Week',
                    labels={'x': 'Day', 'y': 'Number of Orders'})
        st.plotly_chart(fig, use_container_width=True)
    
    # Category Analysis
    st.markdown('<h2 class="section-header">📦 Category Analysis</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Revenue by category
        category_revenue = df.groupby('category')['total_amount'].sum().sort_values(ascending=False)
        fig = px.pie(values=category_revenue.values, names=category_revenue.index,
                    title='Revenue Distribution by Category')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Orders by category
        category_orders = df['category'].value_counts()
        fig = px.bar(x=category_orders.values, y=category_orders.index, orientation='h',
                    title='Number of Orders by Category',
                    labels={'x': 'Number of Orders', 'y': 'Category'})
        st.plotly_chart(fig, use_container_width=True)
    
    # Geographical Analysis
    st.markdown('<h2 class="section-header">🌍 Geographical Analysis</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Revenue by city
        city_revenue = df.groupby('customer_city')['total_amount'].sum().sort_values(ascending=False)
        fig = px.bar(x=city_revenue.index, y=city_revenue.values,
                    title='Revenue by City',
                    labels={'x': 'City', 'y': 'Revenue (₹)'})
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Orders by city
        city_orders = df['customer_city'].value_counts()
        fig = px.pie(values=city_orders.values, names=city_orders.index,
                    title='Orders Distribution by City')
        st.plotly_chart(fig, use_container_width=True)
    
    # Customer Behavior Analysis
    st.markdown('<h2 class="section-header">👥 Customer Behavior</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Payment method distribution
        payment_dist = df['payment_method'].value_counts()
        fig = px.bar(x=payment_dist.index, y=payment_dist.values,
                    title='Payment Method Distribution',
                    labels={'x': 'Payment Method', 'y': 'Count'})
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Customer ratings
        rating_dist = df['customer_rating'].value_counts().sort_index()
        fig = px.bar(x=rating_dist.index, y=rating_dist.values,
                    title='Customer Ratings Distribution',
                    labels={'x': 'Rating', 'y': 'Count'})
        st.plotly_chart(fig, use_container_width=True)
    
    # Delivery Performance
    st.markdown('<h2 class="section-header">⚡ Delivery Performance</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Delivery time distribution
        fig = px.histogram(df, x='delivery_time', nbins=20,
                          title='Delivery Time Distribution',
                          labels={'delivery_time': 'Delivery Time (minutes)'})
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Delivery time by city
        delivery_by_city = df.groupby('customer_city')['delivery_time'].mean().sort_values()
        fig = px.bar(x=delivery_by_city.values, y=delivery_by_city.index, orientation='h',
                    title='Average Delivery Time by City',
                    labels={'x': 'Average Delivery Time (minutes)', 'y': 'City'})
        st.plotly_chart(fig, use_container_width=True)
    
    # Time-based Analysis
    st.markdown('<h2 class="section-header">⏰ Time-based Analysis</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Orders by time of day
        time_dist = df['time_of_day'].value_counts()
        fig = px.bar(x=time_dist.index, y=time_dist.values,
                    title='Orders by Time of Day',
                    labels={'x': 'Time of Day', 'y': 'Number of Orders'})
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Weekend vs Weekday performance
        weekend_stats = df.groupby('is_weekend').agg({
            'total_amount': 'mean',
            'delivery_time': 'mean',
            'customer_rating': 'mean'
        }).reset_index()
        weekend_stats['is_weekend'] = weekend_stats['is_weekend'].map({0: 'Weekday', 1: 'Weekend'})
        
        fig = make_subplots(rows=1, cols=3, subplot_titles=('Avg Order Value', 'Avg Delivery Time', 'Avg Rating'))
        
        fig.add_trace(go.Bar(x=weekend_stats['is_weekend'], y=weekend_stats['total_amount']), row=1, col=1)
        fig.add_trace(go.Bar(x=weekend_stats['is_weekend'], y=weekend_stats['delivery_time']), row=1, col=2)
        fig.add_trace(go.Bar(x=weekend_stats['is_weekend'], y=weekend_stats['customer_rating']), row=1, col=3)
        
        fig.update_layout(height=400, showlegend=False, title_text="Weekend vs Weekday Performance")
        st.plotly_chart(fig, use_container_width=True)
    
    # Raw Data Section
    st.markdown('<h2 class="section-header">📋 Raw Data</h2>', unsafe_allow_html=True)
    
    with st.expander("View Raw Data"):
        st.dataframe(df)
        
        # Download button for filtered data
        csv = df.to_csv(index=False)
        st.download_button(
            label="Download Filtered Data as CSV",
            data=csv,
            file_name=f"blinkit_filtered_data_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv"
        )

if __name__ == "__main__":
    main()