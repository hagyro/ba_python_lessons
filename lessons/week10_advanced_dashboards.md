# Εβδομάδα 10: Προηγμένα Dashboards για Decision Making

## Μαθησιακοί Στόχοι
Μετά το τέλος αυτού του μαθήματος, θα μπορείτε να:
- Δημιουργείτε multi-page dashboards (Overview, Details, Insights)
- Υλοποιείτε advanced filters που αλληλεπιδρούν
- Προσθέτετε drill-down functionality
- Σχεδιάζετε dashboards για διαφορετικά audiences (Executives, Managers, Analysts)
- Εφαρμόζετε best practices για data storytelling

---

## 1. Εισαγωγή: Decision-Making Dashboards

### Τι κάνει ένα Dashboard "Executive-Ready"?

**Basic Dashboard** (Εβδομάδα 9):
- Εμφανίζει δεδομένα
- Βασικά filters
- Στατικά charts

**Executive Dashboard** (Εβδομάδα 10):
- **Storytelling**: Διηγείται μια ιστορία
- **Actionable Insights**: Όχι μόνο "τι", αλλά "γιατί" και "τι να κάνω"
- **Multiple Levels**: Overview → Details → Deep Dive
- **Contextual**: Comparisons (YoY, targets, benchmarks)
- **Interactive**: Drill-down, what-if scenarios

---

### Pyramid of Analytics Dashboards

```
┌─────────────────────────────────────┐
│    EXECUTIVES (C-level)             │  → Overview: KPIs, trends, alerts
│    "Give me the 30-second summary"  │
├─────────────────────────────────────┤
│    MANAGERS (Department heads)      │  → Details: Segment analysis, comparisons
│    "Why did this happen?"           │
├─────────────────────────────────────┤
│    ANALYSTS (Data team)             │  → Deep Dive: Raw data, advanced filters
│    "Let me explore the data"        │
└─────────────────────────────────────┘
```

**Η εβδομάδα 10**: Θα δημιουργήσουμε dashboard που εξυπηρετεί και τα 3 επίπεδα!

---

## 2. Multi-Page Dashboard Architecture

### Δομή Project

```
executive_dashboard/
├── app.py                          # Home page
├── pages/
│   ├── 1_📊_Overview.py           # Executive view
│   ├── 2_🔍_Details.py            # Manager view
│   └── 3_💡_Insights.py           # Analyst view
├── utils/
│   ├── data_loader.py             # Data loading functions
│   ├── charts.py                  # Reusable chart functions
│   └── metrics.py                 # KPI calculations
├── data/
│   └── Sample-Superstore.xlsx
├── requirements.txt
└── README.md
```

---

## 3. Hands-On Lab: Executive Sales Dashboard

### Step 1: Create `utils/data_loader.py`

```python
import pandas as pd
import streamlit as st

@st.cache_data
def load_data():
    """Load and preprocess data"""
    df = pd.read_excel('data/Sample-Superstore.xlsx')

    # Date features
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    df['Ship Date'] = pd.to_datetime(df['Ship Date'])
    df['Year'] = df['Order Date'].dt.year
    df['Month'] = df['Order Date'].dt.month
    df['Quarter'] = df['Order Date'].dt.quarter
    df['Year-Month'] = df['Order Date'].dt.to_period('M').astype(str)
    df['Weekday'] = df['Order Date'].dt.day_name()

    # Calculated fields
    df['Profit Margin'] = (df['Profit'] / df['Sales']) * 100
    df['Discount Rate'] = df['Discount'] * 100
    df['Ship Duration'] = (df['Ship Date'] - df['Order Date']).dt.days

    return df

def apply_filters(df, filters):
    """Apply multiple filters to dataframe"""
    filtered_df = df.copy()

    # Year filter
    if 'year' in filters and filters['year'] != 'All':
        filtered_df = filtered_df[filtered_df['Year'] == filters['year']]

    # Category filter
    if 'category' in filters and filters['category']:
        filtered_df = filtered_df[filtered_df['Category'].isin(filters['category'])]

    # Region filter
    if 'region' in filters and filters['region']:
        filtered_df = filtered_df[filtered_df['Region'].isin(filters['region'])]

    # Date range filter
    if 'date_range' in filters and len(filters['date_range']) == 2:
        start_date, end_date = filters['date_range']
        filtered_df = filtered_df[
            (filtered_df['Order Date'] >= pd.to_datetime(start_date)) &
            (filtered_df['Order Date'] <= pd.to_datetime(end_date))
        ]

    return filtered_df
```

---

### Step 2: Create `utils/metrics.py`

```python
def calculate_kpis(df):
    """Calculate key performance indicators"""
    return {
        'total_sales': df['Sales'].sum(),
        'total_profit': df['Profit'].sum(),
        'total_orders': len(df),
        'avg_order_value': df['Sales'].mean(),
        'profit_margin': (df['Profit'].sum() / df['Sales'].sum() * 100) if df['Sales'].sum() > 0 else 0,
        'total_customers': df['Customer ID'].nunique(),
        'avg_discount': df['Discount'].mean() * 100
    }

def calculate_growth(current_df, previous_df, metric):
    """Calculate growth percentage"""
    current = current_df[metric].sum()
    previous = previous_df[metric].sum()

    if previous == 0:
        return 0

    return ((current - previous) / previous) * 100

def identify_trends(df, metric, periods=3):
    """Identify if metric is trending up, down, or stable"""
    monthly = df.groupby('Year-Month')[metric].sum().tail(periods)

    if len(monthly) < 2:
        return "insufficient_data"

    trend = monthly.diff().mean()

    if trend > 0:
        return "increasing"
    elif trend < 0:
        return "decreasing"
    else:
        return "stable"
```

---

### Step 3: Create `utils/charts.py`

```python
import plotly.express as px
import plotly.graph_objects as go

def create_kpi_card(title, value, delta=None, format_type='number'):
    """Create a KPI card figure"""
    if format_type == 'currency':
        value_formatted = f"${value:,.0f}"
    elif format_type == 'percentage':
        value_formatted = f"{value:.1f}%"
    else:
        value_formatted = f"{value:,.0f}"

    fig = go.Figure(go.Indicator(
        mode="number+delta" if delta else "number",
        value=value,
        delta={'reference': delta, 'relative': True} if delta else None,
        title={'text': title},
        number={'prefix': '$' if format_type == 'currency' else '',
                'suffix': '%' if format_type == 'percentage' else '',
                'valueformat': ',.0f'}
    ))

    fig.update_layout(height=200)
    return fig

def create_trend_chart(df, x_col, y_col, title, show_forecast=False):
    """Create a trend line chart"""
    fig = px.line(df, x=x_col, y=y_col, title=title, markers=True)

    fig.update_layout(
        hovermode='x unified',
        height=400
    )

    return fig

def create_comparison_chart(df, category_col, value_col, title, chart_type='bar'):
    """Create comparison chart (bar or column)"""
    data = df.groupby(category_col)[value_col].sum().reset_index()

    if chart_type == 'bar':
        fig = px.bar(data, x=category_col, y=value_col, title=title,
                     text=value_col, color=category_col)
    else:
        fig = px.bar(data, x=value_col, y=category_col, title=title,
                     text=value_col, orientation='h', color=category_col)

    fig.update_traces(texttemplate='$%{text:.2s}', textposition='outside')
    fig.update_layout(showlegend=False, height=400)

    return fig

def create_distribution_chart(df, category_col, value_col, title):
    """Create pie/donut chart"""
    data = df.groupby(category_col)[value_col].sum().reset_index()

    fig = px.pie(data, values=value_col, names=category_col,
                 title=title, hole=0.4)

    fig.update_traces(textposition='inside', textinfo='percent+label')
    fig.update_layout(height=400)

    return fig

def create_scatter_analysis(df, x_col, y_col, color_col, title):
    """Create scatter plot for correlation analysis"""
    fig = px.scatter(df, x=x_col, y=y_col, color=color_col,
                     title=title, opacity=0.6,
                     hover_data=['Product Name', 'Sales', 'Profit'])

    fig.update_layout(height=400)
    return fig
```

---

### Step 4: Create `app.py` (Home Page)

```python
import streamlit as st

st.set_page_config(
    page_title="Executive Sales Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .feature-box {
        padding: 1.5rem;
        border-radius: 0.5rem;
        background-color: #f0f2f6;
        margin: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown('<h1 class="main-header">📊 Executive Sales Dashboard</h1>', unsafe_allow_html=True)

st.markdown("---")

# Introduction
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-box">
        <h3>📊 Overview</h3>
        <p>Executive summary with key KPIs, trends, and alerts. Perfect for C-level quick insights.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-box">
        <h3>🔍 Details</h3>
        <p>Deep dive into segments, regions, and products. Ideal for managers to identify opportunities.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-box">
        <h3>💡 Insights</h3>
        <p>Advanced analytics with correlations, anomalies, and recommendations for analysts.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Quick Stats
st.subheader("📈 Quick Stats")

from utils.data_loader import load_data
from utils.metrics import calculate_kpis

df = load_data()
kpis = calculate_kpis(df)

col1, col2, col3, col4 = st.columns(4)
col1.metric("💰 Total Sales", f"${kpis['total_sales']:,.0f}")
col2.metric("📈 Total Profit", f"${kpis['total_profit']:,.0f}")
col3.metric("🛒 Orders", f"{kpis['total_orders']:,}")
col4.metric("👥 Customers", f"{kpis['total_customers']:,}")

st.markdown("---")

# Navigation Guide
st.subheader("🧭 Navigation Guide")
st.info("👈 Use the sidebar to navigate between pages:")
st.markdown("""
- **📊 Overview**: Executive-level KPIs and trends
- **🔍 Details**: Segment analysis and comparisons
- **💡 Insights**: Advanced analytics and recommendations
""")

st.markdown("---")

# Footer
st.caption("Built with Streamlit & Plotly | Data source: Sample Superstore")
```

---

### Step 5: Create `pages/1_📊_Overview.py`

```python
import streamlit as st
import pandas as pd
from utils.data_loader import load_data, apply_filters
from utils.metrics import calculate_kpis, calculate_growth
from utils.charts import create_trend_chart, create_distribution_chart

st.set_page_config(page_title="Overview", page_icon="📊", layout="wide")

st.title("📊 Executive Overview")
st.markdown("**High-level insights for quick decision making**")
st.markdown("---")

# Load data
df = load_data()

# === SIDEBAR FILTERS ===
st.sidebar.header("🔧 Filters")
years = ['All'] + sorted(df['Year'].unique().tolist(), reverse=True)
selected_year = st.sidebar.selectbox("Year", years, index=1 if len(years) > 1 else 0)

# Apply filters
filters = {'year': selected_year if selected_year != 'All' else None}
filtered_df = apply_filters(df, filters)

# === KPIs WITH YOY GROWTH ===
st.subheader("📈 Key Performance Indicators")

kpis = calculate_kpis(filtered_df)

# Previous year for comparison
if selected_year != 'All':
    prev_year_df = df[df['Year'] == selected_year - 1]
    sales_growth = calculate_growth(filtered_df, prev_year_df, 'Sales')
    profit_growth = calculate_growth(filtered_df, prev_year_df, 'Profit')
else:
    sales_growth = None
    profit_growth = None

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "💰 Total Sales",
    f"${kpis['total_sales']:,.0f}",
    f"{sales_growth:+.1f}%" if sales_growth else None
)

col2.metric(
    "📈 Total Profit",
    f"${kpis['total_profit']:,.0f}",
    f"{profit_growth:+.1f}%" if profit_growth else None
)

col3.metric(
    "📊 Profit Margin",
    f"{kpis['profit_margin']:.1f}%"
)

col4.metric(
    "🛒 Total Orders",
    f"{kpis['total_orders']:,}"
)

st.markdown("---")

# === ALERTS & INSIGHTS ===
st.subheader("⚠️ Alerts & Key Insights")

# Low profit margin products
low_margin = filtered_df[filtered_df['Profit Margin'] < 0]
if len(low_margin) > 0:
    st.warning(f"⚠️ **{len(low_margin)} orders** with negative profit margin (Total loss: ${-low_margin['Profit'].sum():,.0f})")

# Top performing category
top_category = filtered_df.groupby('Category')['Sales'].sum().idxmax()
st.success(f"✅ **{top_category}** is the top-performing category")

# Trend analysis
from utils.metrics import identify_trends
sales_trend = identify_trends(filtered_df, 'Sales')
if sales_trend == 'increasing':
    st.info("📈 Sales are **trending upward** over the last 3 months")
elif sales_trend == 'decreasing':
    st.error("📉 Sales are **trending downward** - action needed!")

st.markdown("---")

# === CHARTS ROW 1 ===
col1, col2 = st.columns(2)

with col1:
    # Monthly trend
    monthly_sales = filtered_df.groupby('Year-Month')['Sales'].sum().reset_index()
    fig1 = create_trend_chart(monthly_sales, 'Year-Month', 'Sales', 'Monthly Sales Trend')
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    # Category distribution
    fig2 = create_distribution_chart(filtered_df, 'Category', 'Sales', 'Sales Distribution by Category')
    st.plotly_chart(fig2, use_container_width=True)

st.markdown("---")

# === CHARTS ROW 2 ===
col1, col2 = st.columns(2)

with col1:
    # Regional performance
    fig3 = create_distribution_chart(filtered_df, 'Region', 'Sales', 'Sales by Region')
    st.plotly_chart(fig3, use_container_width=True)

with col2:
    # Profit trend
    monthly_profit = filtered_df.groupby('Year-Month')['Profit'].sum().reset_index()
    fig4 = create_trend_chart(monthly_profit, 'Year-Month', 'Profit', 'Monthly Profit Trend')
    st.plotly_chart(fig4, use_container_width=True)

st.markdown("---")

# === TOP PERFORMERS ===
st.subheader("🏆 Top Performers")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("**Top 5 Products**")
    top_products = filtered_df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False).head(5)
    for i, (product, sales) in enumerate(top_products.items(), 1):
        st.write(f"{i}. {product[:30]}... - ${sales:,.0f}")

with col2:
    st.markdown("**Top 5 Customers**")
    top_customers = filtered_df.groupby('Customer Name')['Sales'].sum().sort_values(ascending=False).head(5)
    for i, (customer, sales) in enumerate(top_customers.items(), 1):
        st.write(f"{i}. {customer} - ${sales:,.0f}")

with col3:
    st.markdown("**Top 5 States**")
    top_states = filtered_df.groupby('State')['Sales'].sum().sort_values(ascending=False).head(5)
    for i, (state, sales) in enumerate(top_states.items(), 1):
        st.write(f"{i}. {state} - ${sales:,.0f}")
```

---

### Step 6: Create `pages/2_🔍_Details.py`

```python
import streamlit as st
from utils.data_loader import load_data, apply_filters
from utils.charts import create_comparison_chart, create_scatter_analysis
import plotly.express as px

st.set_page_config(page_title="Details", page_icon="🔍", layout="wide")

st.title("🔍 Detailed Analysis")
st.markdown("**Deep dive into segments, products, and customers**")
st.markdown("---")

# Load data
df = load_data()

# === ADVANCED FILTERS ===
st.sidebar.header("🔧 Advanced Filters")

# Multiple categories
categories = st.sidebar.multiselect(
    "Categories",
    options=df['Category'].unique(),
    default=df['Category'].unique()
)

# Multiple regions
regions = st.sidebar.multiselect(
    "Regions",
    options=df['Region'].unique(),
    default=df['Region'].unique()
)

# Segment
segments = st.sidebar.multiselect(
    "Customer Segment",
    options=df['Segment'].unique(),
    default=df['Segment'].unique()
)

# Date range
date_range = st.sidebar.date_input(
    "Date Range",
    value=(df['Order Date'].min(), df['Order Date'].max())
)

# Apply filters
filters = {
    'category': categories,
    'region': regions,
    'date_range': date_range
}
filtered_df = apply_filters(df, filters)
filtered_df = filtered_df[filtered_df['Segment'].isin(segments)]

st.info(f"📊 Showing **{len(filtered_df):,} orders** based on filters")

st.markdown("---")

# === SEGMENT ANALYSIS ===
st.subheader("👥 Segment Analysis")

segment_analysis = filtered_df.groupby('Segment').agg({
    'Sales': 'sum',
    'Profit': 'sum',
    'Order ID': 'count',
    'Customer ID': 'nunique'
}).rename(columns={'Order ID': 'Orders', 'Customer ID': 'Customers'})

segment_analysis['Avg Order Value'] = segment_analysis['Sales'] / segment_analysis['Orders']
segment_analysis['Profit Margin %'] = (segment_analysis['Profit'] / segment_analysis['Sales'] * 100)

st.dataframe(segment_analysis.style.format({
    'Sales': '${:,.0f}',
    'Profit': '${:,.0f}',
    'Orders': '{:,.0f}',
    'Customers': '{:,.0f}',
    'Avg Order Value': '${:,.2f}',
    'Profit Margin %': '{:.1f}%'
}), use_container_width=True)

st.markdown("---")

# === CATEGORY vs REGION HEATMAP ===
st.subheader("🔥 Sales Heatmap: Category × Region")

pivot = filtered_df.pivot_table(
    values='Sales',
    index='Category',
    columns='Region',
    aggfunc='sum'
)

fig_heatmap = px.imshow(
    pivot,
    text_auto='.2s',
    labels=dict(x='Region', y='Category', color='Sales'),
    title='Sales Distribution',
    color_continuous_scale='Blues'
)
st.plotly_chart(fig_heatmap, use_container_width=True)

st.markdown("---")

# === PRODUCT ANALYSIS ===
st.subheader("📦 Product Performance")

col1, col2 = st.columns(2)

with col1:
    # Top products
    st.markdown("**Top 10 Products by Sales**")
    top_products = filtered_df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False).head(10).reset_index()
    fig_top = px.bar(top_products, x='Sales', y='Product Name',
                     orientation='h', title='Top 10 Products')
    fig_top.update_layout(yaxis={'categoryorder': 'total ascending'})
    st.plotly_chart(fig_top, use_container_width=True)

with col2:
    # Bottom products (losses)
    st.markdown("**Bottom 10 Products by Profit**")
    bottom_products = filtered_df.groupby('Product Name')['Profit'].sum().sort_values().head(10).reset_index()
    fig_bottom = px.bar(bottom_products, x='Profit', y='Product Name',
                        orientation='h', title='Bottom 10 Products', color_discrete_sequence=['red'])
    fig_bottom.update_layout(yaxis={'categoryorder': 'total ascending'})
    st.plotly_chart(fig_bottom, use_container_width=True)

st.markdown("---")

# === DRILL-DOWN TABLE ===
st.subheader("📋 Detailed Data Table")

# Select grouping level
groupby_option = st.selectbox(
    "Group by:",
    ['Product Name', 'Customer Name', 'State', 'City', 'Sub-Category']
)

grouped_data = filtered_df.groupby(groupby_option).agg({
    'Sales': 'sum',
    'Profit': 'sum',
    'Quantity': 'sum',
    'Order ID': 'count'
}).rename(columns={'Order ID': 'Orders'}).sort_values('Sales', ascending=False)

grouped_data['Profit Margin %'] = (grouped_data['Profit'] / grouped_data['Sales'] * 100)

st.dataframe(grouped_data.style.format({
    'Sales': '${:,.0f}',
    'Profit': '${:,.0f}',
    'Quantity': '{:,.0f}',
    'Orders': '{:,.0f}',
    'Profit Margin %': '{:.1f}%'
}).background_gradient(subset=['Profit Margin %'], cmap='RdYlGn'),
    use_container_width=True, height=400)

# Download button
import io
buffer = io.BytesIO()
with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
    grouped_data.to_excel(writer, sheet_name='Analysis')
st.download_button(
    label="📥 Download as Excel",
    data=buffer.getvalue(),
    file_name=f'{groupby_option}_analysis.xlsx',
    mime='application/vnd.ms-excel'
)
```

---

### Step 7: Create `pages/3_💡_Insights.py`

```python
import streamlit as st
import pandas as pd
import plotly.express as px
from utils.data_loader import load_data

st.set_page_config(page_title="Insights", page_icon="💡", layout="wide")

st.title("💡 Advanced Insights & Recommendations")
st.markdown("**Data-driven recommendations for strategic decisions**")
st.markdown("---")

# Load data
df = load_data()

# === CORRELATION ANALYSIS ===
st.subheader("📊 Correlation Analysis: Discount vs Profit Margin")

fig_scatter = px.scatter(
    df,
    x='Discount Rate',
    y='Profit Margin',
    color='Category',
    size='Sales',
    hover_data=['Product Name', 'Sales', 'Profit'],
    title='Impact of Discount on Profit Margin',
    opacity=0.6
)
fig_scatter.add_hline(y=0, line_dash='dash', line_color='red', annotation_text='Break-even')
st.plotly_chart(fig_scatter, use_container_width=True)

# Insight
discount_corr = df[['Discount', 'Profit Margin']].corr().iloc[0, 1]
if discount_corr < -0.3:
    st.warning(f"⚠️ **High discounts are hurting profit margins** (correlation: {discount_corr:.2f})")
    st.markdown("**Recommendation**: Review discount strategy, especially for low-margin products")

st.markdown("---")

# === SHIPPING ANALYSIS ===
st.subheader("📦 Shipping Performance")

col1, col2 = st.columns(2)

with col1:
    # Ship duration by ship mode
    ship_duration = df.groupby('Ship Mode')['Ship Duration'].mean().reset_index()
    fig_ship = px.bar(ship_duration, x='Ship Mode', y='Ship Duration',
                      title='Average Shipping Duration by Mode',
                      text='Ship Duration')
    fig_ship.update_traces(texttemplate='%{text:.1f} days')
    st.plotly_chart(fig_ship, use_container_width=True)

with col2:
    # Ship mode profitability
    ship_profit = df.groupby('Ship Mode').agg({
        'Sales': 'sum',
        'Profit': 'sum'
    }).reset_index()
    ship_profit['Profit Margin %'] = (ship_profit['Profit'] / ship_profit['Sales'] * 100)

    fig_ship_profit = px.bar(ship_profit, x='Ship Mode', y='Profit Margin %',
                             title='Profit Margin by Ship Mode',
                             text='Profit Margin %')
    fig_ship_profit.update_traces(texttemplate='%{text:.1f}%')
    st.plotly_chart(fig_ship_profit, use_container_width=True)

st.markdown("---")

# === CUSTOMER BEHAVIOR ===
st.subheader("👥 Customer Behavior Analysis")

# RFM Analysis (simplified)
from datetime import datetime
reference_date = df['Order Date'].max()

customer_rfm = df.groupby('Customer ID').agg({
    'Order Date': lambda x: (reference_date - x.max()).days,  # Recency
    'Order ID': 'count',  # Frequency
    'Sales': 'sum'  # Monetary
}).rename(columns={
    'Order Date': 'Recency (days)',
    'Order ID': 'Frequency',
    'Sales': 'Monetary'
})

# Segment customers
customer_rfm['Segment'] = 'Regular'
customer_rfm.loc[
    (customer_rfm['Recency (days)'] < 180) &
    (customer_rfm['Frequency'] >= 5) &
    (customer_rfm['Monetary'] > 1000),
    'Segment'
] = 'VIP'
customer_rfm.loc[
    (customer_rfm['Recency (days)'] > 365),
    'Segment'
] = 'At Risk'

segment_counts = customer_rfm['Segment'].value_counts().reset_index()
segment_counts.columns = ['Segment', 'Count']

fig_segments = px.pie(segment_counts, values='Count', names='Segment',
                      title='Customer Segmentation',
                      color_discrete_map={'VIP': 'green', 'Regular': 'blue', 'At Risk': 'red'})
st.plotly_chart(fig_segments, use_container_width=True)

# Recommendations
at_risk_count = (customer_rfm['Segment'] == 'At Risk').sum()
if at_risk_count > 0:
    st.warning(f"⚠️ **{at_risk_count} customers** are at risk of churning (no orders in 12+ months)")
    st.markdown("**Recommendation**: Launch re-engagement campaign with special offers")

st.markdown("---")

# === PROFITABILITY ISSUES ===
st.subheader("⚠️ Loss-Making Products & Categories")

# Sub-categories with losses
subcat_profit = df.groupby('Sub-Category')['Profit'].sum().sort_values().head(5).reset_index()

fig_losses = px.bar(subcat_profit, x='Profit', y='Sub-Category',
                    orientation='h', title='Sub-Categories with Highest Losses',
                    text='Profit', color_discrete_sequence=['red'])
fig_losses.update_traces(texttemplate='$%{text:,.0f}')
st.plotly_chart(fig_losses, use_container_width=True)

# Recommendations
worst_subcat = subcat_profit.iloc[0]['Sub-Category']
worst_loss = -subcat_profit.iloc[0]['Profit']
st.error(f"🚨 **{worst_subcat}** is causing ${worst_loss:,.0f} in losses")
st.markdown(f"""
**Recommendations for {worst_subcat}**:
1. Review pricing strategy
2. Negotiate better supplier terms
3. Consider discontinuing low-margin products
4. Reduce discounts on this category
""")

st.markdown("---")

# === ACTIONABLE RECOMMENDATIONS ===
st.subheader("🎯 Top 5 Actionable Recommendations")

recommendations = [
    {
        "Priority": "🔴 High",
        "Action": "Reduce discounts on low-margin products",
        "Impact": "Increase profit margin by 3-5%",
        "Effort": "Low"
    },
    {
        "Priority": "🔴 High",
        "Action": "Re-engage 'At Risk' customers",
        "Impact": f"Potential ${at_risk_count * 500:,.0f} revenue recovery",
        "Effort": "Medium"
    },
    {
        "Priority": "🟡 Medium",
        "Action": f"Review {worst_subcat} pricing/sourcing",
        "Impact": f"Reduce losses by ${worst_loss:,.0f}",
        "Effort": "High"
    },
    {
        "Priority": "🟡 Medium",
        "Action": "Optimize shipping costs",
        "Impact": "Reduce shipping expenses by 10-15%",
        "Effort": "Medium"
    },
    {
        "Priority": "🟢 Low",
        "Action": "Expand top-performing product lines",
        "Impact": "Increase sales by 5-10%",
        "Effort": "High"
    }
]

st.table(pd.DataFrame(recommendations))
```

---

## 4. Advanced Features Implementation

### Feature 1: Drill-Down Functionality

```python
# In Details page, add drill-down
if 'drill_down_category' not in st.session_state:
    st.session_state.drill_down_category = None

# Click handler
selected_category = st.selectbox("Select Category to drill down", df['Category'].unique())

if st.button("Drill Down"):
    st.session_state.drill_down_category = selected_category

if st.session_state.drill_down_category:
    drilled_df = df[df['Category'] == st.session_state.drill_down_category]
    st.write(f"### Showing details for {st.session_state.drill_down_category}")
    # Show sub-category analysis...
```

---

### Feature 2: What-If Scenarios

```python
st.subheader("🔮 What-If Scenario: Discount Optimization")

current_avg_discount = df['Discount'].mean() * 100
new_discount = st.slider("Adjust average discount", 0.0, 50.0, current_avg_discount)

# Estimate impact
discount_change = (new_discount - current_avg_discount) / 100
estimated_profit_change = df['Sales'].sum() * discount_change

st.metric(
    "Estimated Profit Impact",
    f"${-estimated_profit_change:,.0f}",
    f"{-discount_change*100:.1f}%"
)

if discount_change < 0:
    st.success(f"✅ Reducing discount by {-discount_change*100:.1f}% could increase profit by ${-estimated_profit_change:,.0f}")
else:
    st.warning(f"⚠️ Increasing discount by {discount_change*100:.1f}% may reduce profit by ${estimated_profit_change:,.0f}")
```

---

## 5. Best Practices για Executive Dashboards

### ✅ DO

1. **Start with the Why**
   - Τι decision θέλει να πάρει ο user;
   - Overview page = "What should I know?"
   - Details page = "Where should I look?"
   - Insights page = "What should I do?"

2. **Progressive Disclosure**
   - High-level → Details → Deep Dive
   - Μην υπερφορτώνετε την πρώτη σελίδα

3. **Actionable Insights**
   - Όχι μόνο "Sales are down 10%"
   - Αλλά "Sales are down 10% because of X, recommend doing Y"

4. **Contextual Comparisons**
   - YoY growth
   - vs Targets
   - vs Benchmarks

5. **Visual Hierarchy**
   - KPIs στην κορυφή
   - Charts στη μέση
   - Tables στο τέλος

---

### ❌ DON'T

1. **Too many filters**: 3-5 filters max στο sidebar
2. **No narrative**: Dashboards πρέπει να διηγούνται ιστορία
3. **Raw numbers χωρίς context**: "Sales = $1M" > "Sales = $1M (+15% YoY)"
4. **No recommendations**: Μην αφήνετε τον user να αναρωτιέται "So what?"
5. **Inconsistent styling**: Ίδια χρώματα/fonts σε όλες τις σελίδες

---

## 6. Deployment Checklist

### Pre-Deployment
- [ ] Test όλα τα filters
- [ ] Test σε mobile/tablet
- [ ] Optimize performance (caching)
- [ ] Add error handling
- [ ] Create requirements.txt
- [ ] Write README.md

### Deployment
- [ ] Push to GitHub
- [ ] Deploy στο Streamlit Cloud
- [ ] Test το production URL
- [ ] Share με stakeholders

---

## 7. Πρακτική Εργασία (Assignment)

### Στόχος
Δημιουργήστε ένα **production-ready multi-page executive dashboard** για το Sample Superstore dataset.

### Requirements

#### Technical (60%)
1. **3 pages**: Overview, Details, Insights
2. **Modular code**: utils/data_loader.py, utils/charts.py, utils/metrics.py
3. **Caching**: @st.cache_data για load_data()
4. **Advanced filters**: Year, Category, Region, Date Range, Segment
5. **Download functionality**: Excel export

#### Content (40%)
**Overview Page**:
- 4+ KPIs με YoY comparison
- 2+ alerts/insights
- 4 charts (trend, distribution, comparison)

**Details Page**:
- Segment analysis table
- Heatmap (Category × Region)
- Drill-down functionality
- Detailed data table με grouping options

**Insights Page**:
- Correlation analysis (Discount vs Profit)
- Customer segmentation (RFM ή παρόμοιο)
- Loss-making products/categories
- 5+ actionable recommendations

### Bonus Points (+15%)
- What-if scenario analysis
- Custom theme/branding
- Animations
- Deploy to Streamlit Cloud

### Deliverables
- GitHub repository
- README.md με screenshots
- Streamlit Cloud URL (bonus)

---

## Ασκήσεις Αυτο-Αξιολόγησης

### Level 1: Basic
1. Δημιουργήστε 3-page app με βασικό navigation
2. Προσθέστε KPIs με YoY growth στο Overview
3. Δημιουργήστε heatmap στο Details page

### Level 2: Intermediate
4. Υλοποιήστε modular code structure (utils/)
5. Προσθέστε drill-down functionality
6. Δημιουργήστε RFM customer segmentation

### Level 3: Advanced
7. Προσθέστε what-if scenario analysis
8. Δημιουργήστε automated recommendations engine
9. Deploy στο Streamlit Cloud με custom domain

---

## Πηγές & Περαιτέρω Μελέτη

### Documentation
- [Streamlit Multi-Page Apps](https://docs.streamlit.io/library/get-started/multipage-apps)
- [Dashboard Design Patterns](https://www.dashboarddesignpatterns.com/)

### Books
- "Information Dashboard Design" - Stephen Few
- "Storytelling with Data" - Cole Nussbaumer Knaflic

### Examples
- [Streamlit Gallery - Dashboards](https://streamlit.io/gallery?category=dashboards)

---

## Προετοιμασία για την Επόμενη Εβδομάδα

### Εβδομάδα 11: Εταιρική Εμφάνιση και Branding
Θα μάθουμε:
- Custom CSS για branding
- Logos, χρώματα, fonts
- Responsive design
- Final project workshop

### To-Do
1. Ολοκληρώστε το multi-page dashboard
2. Test σε διαφορετικές οθόνες
3. Deploy στο Streamlit Cloud

---

**Καλή Επιτυχία!** 🚀

Για ερωτήσεις: eClass Forum ή hagyropoulos@unipi.gr
