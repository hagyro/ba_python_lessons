"""
Εβδομάδα 13 - Lab Exercise 1: Complete Dashboard με AI Workflow
==============================================================

Στόχος: Δημιουργήστε ένα production-ready Streamlit dashboard με AI assistance

Structure:
- app.py (αυτό το file) - Main entry point
- pages/1_Overview.py - Overview metrics και KPIs
- pages/2_Products.py - Product analysis
- pages/3_Customers.py - Customer insights
- utils/data_loader.py - Data loading με caching
- utils/visualizations.py - Reusable chart functions

Οδηγίες:
1. Ξεκινήστε με το app.py (home page)
2. Χρησιμοποιήστε Gemini για να δημιουργήσετε κάθε component
3. Test incrementally
4. Προσθέστε styling και branding
"""

import streamlit as st
import pandas as pd
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Retail Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# TODO: Import your utility functions
# from utils.data_loader import load_data
# from utils.visualizations import create_metric_card


def main():
    """
    Main dashboard home page
    """

    # TODO 1: Add custom CSS για styling
    # Prompt για Gemini:
    # """
    # Create custom CSS για Streamlit dashboard με:
    # - Professional color scheme (blues και grays)
    # - Custom metric cards με hover effects
    # - Better spacing και typography
    # - Responsive design
    # """

    st.markdown("""
        <style>
        /* TODO: Add your custom CSS here */
        </style>
    """, unsafe_allow_html=True)


    # Header
    st.title("📊 Retail Analytics Dashboard")
    st.markdown("---")

    # TODO 2: Add sidebar με filters
    # Prompt:
    # """
    # Create a Streamlit sidebar με:
    # - Date range selector
    # - Country multi-select filter
    # - Revenue range slider
    # - "Apply Filters" button
    # - "Reset Filters" button
    # """

    with st.sidebar:
        st.header("🎛️ Filters")
        # TODO: Add filter components


    # TODO 3: Load data
    # Prompt:
    # """
    # Create a @st.cache_data function που:
    # - Loads CSV data
    # - Handles missing values
    # - Calculates Revenue column
    # - Parses dates
    # - Returns cleaned DataFrame
    # - Shows loading spinner
    # - Has error handling
    # """

    # with st.spinner("Loading data..."):
    #     df = load_data('../../datasets/online_retail.csv')


    # TODO 4: Display Key Metrics
    # Prompt:
    # """
    # Create a 4-column layout με metric cards:
    # 1. Total Revenue (με currency formatting)
    # 2. Total Transactions (με number formatting)
    # 3. Unique Customers (με percentage growth)
    # 4. Average Order Value (με trend indicator)
    #
    # Each card should show:
    # - Icon
    # - Metric value
    # - Delta from previous period
    # - Color-coded trend (green up, red down)
    # """

    st.subheader("📈 Key Performance Indicators")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        # TODO: Total Revenue metric
        st.metric("Total Revenue", "£X,XXX,XXX", "±X%")

    with col2:
        # TODO: Total Transactions metric
        pass

    with col3:
        # TODO: Unique Customers metric
        pass

    with col4:
        # TODO: Average Order Value metric
        pass

    st.markdown("---")


    # TODO 5: Add visualizations
    # Prompt:
    # """
    # Create a 2-column layout με:
    # 1. Left: Monthly revenue trend line chart
    # 2. Right: Top 10 countries bar chart
    #
    # Both charts should:
    # - Use Plotly για interactivity
    # - Have professional styling
    # - Show tooltips με detailed info
    # - Be responsive
    # """

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📅 Revenue Trend")
        # TODO: Add revenue trend chart

    with col2:
        st.subheader("🌍 Top Countries")
        # TODO: Add top countries chart


    # TODO 6: Add insights section
    # Prompt:
    # """
    # Create an "AI Insights" section που δείχνει:
    # - Top 3 automated insights από τα data
    # - Formatted με icons και colored boxes
    # - Examples:
    #   - "Revenue increased 15% compared to last month"
    #   - "UK contributes 85% of total revenue"
    #   - "Average order value is £25.30"
    # """

    st.markdown("---")
    st.subheader("💡 Quick Insights")
    # TODO: Add insights


    # Footer
    st.markdown("---")
    st.markdown("""
        <div style='text-align: center; color: gray; padding: 20px;'>
            Retail Analytics Dashboard | Built with Streamlit & AI 🚀
        </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()


# TESTING CHECKLIST:
# ==================
# □ App loads χωρίς errors
# □ Data loads successfully με caching
# □ Filters work correctly
# □ Metrics display accurate values
# □ Charts render properly
# □ Responsive σε διαφορετικά screen sizes
# □ No performance issues
# □ Error handling works
#
# RUN: streamlit run app.py
