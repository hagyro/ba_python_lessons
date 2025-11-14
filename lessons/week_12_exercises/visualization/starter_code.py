"""
Εβδομάδα 12 - Άσκηση 2: Visualization με Natural Language
=========================================================

Στόχος: Δημιουργήστε interactive Plotly visualizations χρησιμοποιώντας
        natural language prompts με το Gemini

Οδηγίες:
1. Χρησιμοποιήστε Gemini για να μετατρέψετε τα natural language prompts
   σε Plotly code
2. Προσαρμόστε το styling και τα χρώματα
3. Προσθέστε interactivity (hover info, zoom, filters)
"""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots


# TODO 1: Monthly Revenue Trend
# ============================
# Natural Language Prompt για Gemini:
# """
# Create an interactive line chart με Plotly που δείχνει monthly revenue trends.
#
# Requirements:
# - X-axis: Month-Year
# - Y-axis: Total Revenue (σε thousands)
# - Include markers on data points
# - Add hover info showing exact revenue and transaction count
# - Use a professional blue color scheme
# - Add title "Monthly Revenue Trend" και axis labels
# - Make it responsive for different screen sizes
# """

def create_monthly_revenue_chart(df: pd.DataFrame):
    """
    TODO: Implement με AI assistance
    """
    pass


# TODO 2: Top 10 Countries Bar Chart
# ==================================
# Natural Language Prompt:
# """
# Create a horizontal bar chart showing Top 10 countries by revenue.
#
# Requirements:
# - Sort by revenue descending
# - Use different colors for each bar
# - Show revenue values on bars
# - Add hover showing revenue, transaction count, and average order value
# - Professional formatting with proper currency symbols
# - Include a subtle grid
# """

def create_top_countries_chart(df: pd.DataFrame):
    """
    TODO: Implement με AI assistance
    """
    pass


# TODO 3: Product Category Distribution
# =====================================
# Natural Language Prompt:
# """
# Create an interactive pie chart showing product category distribution.
#
# Requirements:
# - Show percentage and count
# - Use a vibrant color palette
# - Add drill-down capability (click to see details)
# - Show top 10 categories, group rest as "Other"
# - Include hover info with revenue contribution
# """

def create_category_distribution_chart(df: pd.DataFrame):
    """
    TODO: Implement με AI assistance
    """
    pass


# BONUS TODO 4: Combined Dashboard
# ================================
# Natural Language Prompt:
# """
# Create a multi-panel dashboard με 4 charts σε 2x2 grid:
# 1. Revenue trend (line chart)
# 2. Top countries (bar chart)
# 3. Category distribution (pie chart)
# 4. Daily transaction heatmap
#
# Requirements:
# - Use plotly subplots
# - Consistent color scheme across all charts
# - Responsive layout
# - Shared hover effects where applicable
# - Professional title and spacing
# """

def create_combined_dashboard(df: pd.DataFrame):
    """
    TODO: Advanced - Implement με AI assistance
    """
    pass


if __name__ == "__main__":
    # Load sample data
    # df = pd.read_csv('../../datasets/online_retail.csv')

    # Test your charts
    # fig1 = create_monthly_revenue_chart(df)
    # fig1.show()

    # fig2 = create_top_countries_chart(df)
    # fig2.show()

    # fig3 = create_category_distribution_chart(df)
    # fig3.show()

    # BONUS:
    # fig4 = create_combined_dashboard(df)
    # fig4.show()

    print("📊 Create your visualizations με AI assistance!")
    print("   Use Ctrl+I (or Cmd+I) to open Gemini και copy-paste τα prompts")
