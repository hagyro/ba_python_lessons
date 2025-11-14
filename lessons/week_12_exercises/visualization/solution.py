"""
Εβδομάδα 12 - Άσκηση 2: Visualization με Natural Language - ΛΥΣΗ
================================================================

Παράδειγμα λύσης με Plotly visualizations
"""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np


def create_monthly_revenue_chart(df: pd.DataFrame) -> go.Figure:
    """
    Interactive line chart για monthly revenue trends
    """
    # Prepare data
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
    df['Revenue'] = df['Quantity'] * df['UnitPrice']
    df['YearMonth'] = df['InvoiceDate'].dt.to_period('M').astype(str)

    # Aggregate by month
    monthly_data = df.groupby('YearMonth').agg({
        'Revenue': 'sum',
        'InvoiceNo': 'count'
    }).reset_index()

    monthly_data['Revenue_K'] = monthly_data['Revenue'] / 1000

    # Create chart
    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=monthly_data['YearMonth'],
        y=monthly_data['Revenue_K'],
        mode='lines+markers',
        name='Revenue',
        line=dict(color='#2E86AB', width=3),
        marker=dict(size=8, color='#2E86AB'),
        hovertemplate=(
            '<b>%{x}</b><br>' +
            'Revenue: £%{customdata[0]:,.0f}<br>' +
            'Transactions: %{customdata[1]:,}<br>' +
            '<extra></extra>'
        ),
        customdata=monthly_data[['Revenue', 'InvoiceNo']].values
    ))

    fig.update_layout(
        title={
            'text': '📈 Monthly Revenue Trend',
            'x': 0.5,
            'xanchor': 'center',
            'font': {'size': 24, 'family': 'Arial, sans-serif'}
        },
        xaxis_title='Month',
        yaxis_title='Revenue (£ thousands)',
        hovermode='x unified',
        template='plotly_white',
        height=500,
        font=dict(family='Arial, sans-serif', size=12),
        showlegend=False
    )

    fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor='#E5E5E5')
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='#E5E5E5')

    return fig


def create_top_countries_chart(df: pd.DataFrame) -> go.Figure:
    """
    Horizontal bar chart για top 10 countries
    """
    df['Revenue'] = df['Quantity'] * df['UnitPrice']

    # Aggregate by country
    country_data = df.groupby('Country').agg({
        'Revenue': 'sum',
        'InvoiceNo': 'nunique',
        'CustomerID': 'nunique'
    }).reset_index()

    country_data['AvgOrderValue'] = country_data['Revenue'] / country_data['InvoiceNo']
    country_data = country_data.nlargest(10, 'Revenue')

    # Create color scale
    colors = px.colors.sequential.Blues_r[:10]

    fig = go.Figure()

    fig.add_trace(go.Bar(
        y=country_data['Country'],
        x=country_data['Revenue'],
        orientation='h',
        marker=dict(
            color=colors,
            line=dict(color='white', width=2)
        ),
        text=country_data['Revenue'].apply(lambda x: f'£{x:,.0f}'),
        textposition='outside',
        hovertemplate=(
            '<b>%{y}</b><br>' +
            'Revenue: £%{x:,.0f}<br>' +
            'Transactions: %{customdata[0]:,}<br>' +
            'Customers: %{customdata[1]:,}<br>' +
            'Avg Order: £%{customdata[2]:,.2f}<br>' +
            '<extra></extra>'
        ),
        customdata=country_data[['InvoiceNo', 'CustomerID', 'AvgOrderValue']].values
    ))

    fig.update_layout(
        title={
            'text': '🌍 Top 10 Countries by Revenue',
            'x': 0.5,
            'xanchor': 'center',
            'font': {'size': 24}
        },
        xaxis_title='Total Revenue (£)',
        yaxis_title='',
        height=500,
        template='plotly_white',
        font=dict(family='Arial, sans-serif', size=12)
    )

    fig.update_yaxes(categoryorder='total ascending')

    return fig


def create_category_distribution_chart(df: pd.DataFrame) -> go.Figure:
    """
    Pie chart για product category distribution
    """
    df['Revenue'] = df['Quantity'] * df['UnitPrice']

    # Για απλότητα, θεωρούμε Description ως category
    # Στην πράξη θα χρησιμοποιούσατε proper categorization
    category_data = df.groupby('Description')['Revenue'].sum().nlargest(10)

    # Group rest as "Other"
    top_10_revenue = category_data.sum()
    total_revenue = df['Revenue'].sum()
    other_revenue = total_revenue - top_10_revenue

    # Combine data
    categories = list(category_data.index) + ['Other']
    revenues = list(category_data.values) + [other_revenue]

    fig = go.Figure()

    fig.add_trace(go.Pie(
        labels=categories,
        values=revenues,
        hovertemplate=(
            '<b>%{label}</b><br>' +
            'Revenue: £%{value:,.0f}<br>' +
            'Percentage: %{percent}<br>' +
            '<extra></extra>'
        ),
        textinfo='label+percent',
        textposition='auto',
        marker=dict(
            colors=px.colors.qualitative.Set3,
            line=dict(color='white', width=2)
        ),
        pull=[0.1 if i == 0 else 0 for i in range(len(categories))]
    ))

    fig.update_layout(
        title={
            'text': '📦 Top Product Categories',
            'x': 0.5,
            'xanchor': 'center',
            'font': {'size': 24}
        },
        height=500,
        font=dict(family='Arial, sans-serif', size=12),
        showlegend=True
    )

    return fig


def create_combined_dashboard(df: pd.DataFrame) -> go.Figure:
    """
    Combined dashboard με 4 charts
    """
    # Prepare data
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
    df['Revenue'] = df['Quantity'] * df['UnitPrice']
    df['YearMonth'] = df['InvoiceDate'].dt.to_period('M').astype(str)
    df['DayOfWeek'] = df['InvoiceDate'].dt.day_name()
    df['Hour'] = df['InvoiceDate'].dt.hour

    # Create subplots
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=(
            'Monthly Revenue Trend',
            'Top 5 Countries',
            'Revenue by Day of Week',
            'Hourly Transaction Heatmap'
        ),
        specs=[
            [{'type': 'scatter'}, {'type': 'bar'}],
            [{'type': 'bar'}, {'type': 'heatmap'}]
        ],
        vertical_spacing=0.12,
        horizontal_spacing=0.1
    )

    # 1. Revenue trend
    monthly = df.groupby('YearMonth')['Revenue'].sum().reset_index()
    fig.add_trace(
        go.Scatter(
            x=monthly['YearMonth'],
            y=monthly['Revenue']/1000,
            mode='lines+markers',
            line=dict(color='#2E86AB', width=2),
            marker=dict(size=6),
            name='Revenue'
        ),
        row=1, col=1
    )

    # 2. Top countries
    countries = df.groupby('Country')['Revenue'].sum().nlargest(5).reset_index()
    fig.add_trace(
        go.Bar(
            x=countries['Country'],
            y=countries['Revenue'],
            marker=dict(color='#A23B72'),
            name='Countries'
        ),
        row=1, col=2
    )

    # 3. Revenue by day of week
    day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    daily = df.groupby('DayOfWeek')['Revenue'].sum().reindex(day_order).reset_index()
    fig.add_trace(
        go.Bar(
            x=daily['DayOfWeek'],
            y=daily['Revenue'],
            marker=dict(color='#F18F01'),
            name='Daily'
        ),
        row=2, col=1
    )

    # 4. Heatmap
    heatmap_data = df.groupby(['DayOfWeek', 'Hour']).size().reset_index(name='Count')
    heatmap_pivot = heatmap_data.pivot(index='DayOfWeek', columns='Hour', values='Count')
    heatmap_pivot = heatmap_pivot.reindex(day_order)

    fig.add_trace(
        go.Heatmap(
            z=heatmap_pivot.values,
            x=heatmap_pivot.columns,
            y=heatmap_pivot.index,
            colorscale='YlOrRd',
            name='Heatmap'
        ),
        row=2, col=2
    )

    # Update layout
    fig.update_layout(
        title={
            'text': '📊 Business Analytics Dashboard',
            'x': 0.5,
            'xanchor': 'center',
            'font': {'size': 28, 'family': 'Arial, sans-serif'}
        },
        height=800,
        showlegend=False,
        template='plotly_white',
        font=dict(family='Arial, sans-serif', size=10)
    )

    # Update axes
    fig.update_xaxes(title_text="Month", row=1, col=1)
    fig.update_yaxes(title_text="Revenue (£K)", row=1, col=1)
    fig.update_yaxes(title_text="Revenue (£)", row=1, col=2)
    fig.update_yaxes(title_text="Revenue (£)", row=2, col=1)
    fig.update_xaxes(title_text="Hour", row=2, col=2)
    fig.update_yaxes(title_text="Day", row=2, col=2)

    return fig


if __name__ == "__main__":
    try:
        # Load data
        print("📊 Loading data...")
        df = pd.read_csv('../../datasets/online_retail.csv', encoding='latin-1')
        df = df[df['Quantity'] > 0]  # Remove returns
        df = df[df['UnitPrice'] > 0]  # Remove invalid prices

        print("Creating visualizations...")

        # Create charts
        fig1 = create_monthly_revenue_chart(df)
        fig1.write_html('monthly_revenue.html')
        print("✓ Created: monthly_revenue.html")

        fig2 = create_top_countries_chart(df)
        fig2.write_html('top_countries.html')
        print("✓ Created: top_countries.html")

        fig3 = create_category_distribution_chart(df)
        fig3.write_html('category_distribution.html')
        print("✓ Created: category_distribution.html")

        fig4 = create_combined_dashboard(df)
        fig4.write_html('combined_dashboard.html')
        print("✓ Created: combined_dashboard.html")

        print("\n✅ All visualizations created successfully!")
        print("   Open the HTML files in your browser to view them.")

    except FileNotFoundError:
        print("❌ Dataset not found. Please download the Online Retail dataset first.")
    except Exception as e:
        print(f"❌ Error: {str(e)}")
