# Εβδομάδα 9: Το Πρώτο σας Analytics Dashboard με Streamlit

## Μαθησιακοί Στόχοι
Μετά το τέλος αυτού του μαθήματος, θα μπορείτε να:
- Δημιουργείτε διαδραστικά web dashboards με Streamlit
- Συνδυάζετε Plotly charts σε μια unified εφαρμογή
- Προσθέτετε filters, widgets, και user interactions
- Δημιουργείτε layout με columns και containers
- Deploy το dashboard σας (local ή cloud)

---

## 1. Τι είναι το Streamlit;

### Ορισμός
**Streamlit** είναι ένα Python framework για δημιουργία **web applications** με **zero HTML/CSS/JavaScript**.

### Γιατί Streamlit;
**Παραδοσιακός Τρόπος** (Web Developer):
```html
<!-- Χρειάζεστε HTML, CSS, JavaScript, Flask/Django... -->
<div id="chart"></div>
<script>
  // 100+ lines of JavaScript...
</script>
```

**Streamlit Τρόπος** (Data Analyst):
```python
import streamlit as st
import plotly.express as px

st.title("My Dashboard")
fig = px.bar(...)
st.plotly_chart(fig)
```

**Result**: Web app σε 5 γραμμές Python! 🚀

### Streamlit vs Alternatives

| Feature | Streamlit | Dash (Plotly) | Flask + HTML | Tableau |
|---|---|---|---|---|
| **Coding** | Python only | Python + callbacks | Python + HTML/CSS/JS | No code |
| **Learning Curve** | Easy | Medium | Hard | Easy |
| **Customization** | Medium | High | Very High | Low |
| **Deployment** | Easy (Streamlit Cloud) | Medium | Hard | Easy |
| **Cost** | Free | Free | Free | $$$ |

**Best for**: Business Analysts που θέλουν custom dashboards χωρίς web development!

---

## 2. Installation & First App

### Installation
```bash
uv pip install streamlit pandas plotly openpyxl
```

### Πρώτο Streamlit App
**Βήμα 1**: Δημιουργήστε file `app.py`:
```python
import streamlit as st

st.title("Hello, Streamlit! 👋")
st.write("This is my first dashboard")

# Add a slider
age = st.slider("How old are you?", 0, 100, 25)
st.write(f"You are {age} years old")

# Add a button
if st.button("Click me!"):
    st.balloons()  # Celebration animation!
```

**Βήμα 2**: Τρέξτε το app:
```bash
streamlit run app.py
```

**Result**: Browser ανοίγει αυτόματα στο `http://localhost:8501` με το dashboard! 🎉

---

## 3. Streamlit Basics: Widgets & Layout

### 3.1 Text Elements
```python
import streamlit as st

# Title (H1)
st.title("Sales Dashboard")

# Header (H2)
st.header("Overview")

# Subheader (H3)
st.subheader("KPIs")

# Plain text
st.write("This is regular text")

# Markdown
st.markdown("**Bold** and *Italic* text")

# Code
st.code("print('Hello')", language='python')

# LaTeX
st.latex(r"\bar{x} = \frac{1}{n} \sum_{i=1}^{n} x_i")
```

---

### 3.2 Data Display
```python
import streamlit as st
import pandas as pd

df = pd.read_excel('Sample-Superstore.xlsx')

# Display DataFrame (interactive table)
st.dataframe(df.head(10))

# Static table
st.table(df.head(5))

# Metrics (KPI cards)
col1, col2, col3 = st.columns(3)
col1.metric("Total Sales", "$2.3M", "+12%")
col2.metric("Total Profit", "$286K", "+8%")
col3.metric("Orders", "9,994", "+5%")

# JSON
st.json({'name': 'John', 'age': 30})
```

---

### 3.3 Input Widgets
```python
import streamlit as st

# Text input
name = st.text_input("Enter your name", "John Doe")

# Number input
age = st.number_input("Enter age", min_value=0, max_value=100, value=25)

# Slider
rating = st.slider("Rate this product", 1, 5, 3)

# Select box (dropdown)
category = st.selectbox("Select category", ["Furniture", "Technology", "Office Supplies"])

# Multi-select
regions = st.multiselect("Select regions", ["East", "West", "Central", "South"], default=["East", "West"])

# Checkbox
show_data = st.checkbox("Show raw data")
if show_data:
    st.write("Here is the data...")

# Radio buttons
chart_type = st.radio("Chart type", ["Bar", "Line", "Pie"])

# Date input
start_date = st.date_input("Start date")

# File uploader
uploaded_file = st.file_uploader("Upload Excel file", type=['xlsx', 'csv'])
```

---

### 3.4 Layout: Columns & Containers
```python
import streamlit as st

# === Columns ===
col1, col2, col3 = st.columns(3)
with col1:
    st.header("Column 1")
    st.write("Content 1")
with col2:
    st.header("Column 2")
    st.write("Content 2")
with col3:
    st.header("Column 3")
    st.write("Content 3")

# === Expander (collapsible section) ===
with st.expander("Click to expand"):
    st.write("Hidden content here")

# === Container ===
with st.container():
    st.write("This is inside a container")

# === Sidebar ===
st.sidebar.title("Filters")
category_filter = st.sidebar.selectbox("Category", ["All", "Furniture", "Technology"])
```

---

## 4. Hands-On Lab: Sales Performance Dashboard

### Complete Dashboard Code

Create `sales_dashboard.py`:

```python
import streamlit as st
import pandas as pd
import plotly.express as px

# === PAGE CONFIG ===
st.set_page_config(
    page_title="Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

# === LOAD DATA ===
@st.cache_data  # Cache για γρήγορη φόρτωση
def load_data():
    df = pd.read_excel('Sample-Superstore.xlsx')
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    df['Year'] = df['Order Date'].dt.year
    df['Month'] = df['Order Date'].dt.to_period('M').astype(str)
    return df

df = load_data()

# === SIDEBAR FILTERS ===
st.sidebar.header("Filters")

# Year filter
years = ['All'] + sorted(df['Year'].unique().tolist())
selected_year = st.sidebar.selectbox("Select Year", years)

# Category filter
categories = ['All'] + sorted(df['Category'].unique().tolist())
selected_category = st.sidebar.selectbox("Select Category", categories)

# Region filter
regions = st.sidebar.multiselect("Select Regions",
                                  options=df['Region'].unique(),
                                  default=df['Region'].unique())

# === FILTER DATA ===
filtered_df = df.copy()

if selected_year != 'All':
    filtered_df = filtered_df[filtered_df['Year'] == selected_year]

if selected_category != 'All':
    filtered_df = filtered_df[filtered_df['Category'] == selected_category]

if regions:
    filtered_df = filtered_df[filtered_df['Region'].isin(regions)]

# === TITLE ===
st.title("📊 Sales Performance Dashboard")
st.markdown("---")

# === KPIs ===
total_sales = filtered_df['Sales'].sum()
total_profit = filtered_df['Profit'].sum()
total_orders = len(filtered_df)
profit_margin = (total_profit / total_sales * 100) if total_sales > 0 else 0

col1, col2, col3, col4 = st.columns(4)
col1.metric("💰 Total Sales", f"${total_sales:,.0f}")
col2.metric("📈 Total Profit", f"${total_profit:,.0f}")
col3.metric("🛒 Orders", f"{total_orders:,}")
col4.metric("📊 Profit Margin", f"{profit_margin:.1f}%")

st.markdown("---")

# === CHARTS ROW 1 ===
col1, col2 = st.columns(2)

with col1:
    st.subheader("Sales by Category")
    category_sales = filtered_df.groupby('Category')['Sales'].sum().reset_index()
    fig1 = px.bar(category_sales, x='Category', y='Sales',
                  text='Sales', color='Category')
    fig1.update_traces(texttemplate='$%{text:.2s}', textposition='outside')
    fig1.update_layout(showlegend=False, height=400)
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    st.subheader("Sales by Region")
    region_sales = filtered_df.groupby('Region')['Sales'].sum().reset_index()
    fig2 = px.pie(region_sales, values='Sales', names='Region', hole=0.4)
    fig2.update_layout(height=400)
    st.plotly_chart(fig2, use_container_width=True)

st.markdown("---")

# === CHARTS ROW 2 ===
st.subheader("Monthly Sales Trend")
monthly_sales = filtered_df.groupby('Month')['Sales'].sum().reset_index()
fig3 = px.line(monthly_sales, x='Month', y='Sales', markers=True)
fig3.update_layout(height=400, hovermode='x unified')
st.plotly_chart(fig3, use_container_width=True)

st.markdown("---")

# === DATA TABLE ===
with st.expander("📋 View Raw Data"):
    st.dataframe(filtered_df, use_container_width=True)

# === FOOTER ===
st.markdown("---")
st.caption("Data source: Sample Superstore | Built with Streamlit & Plotly")
```

**Run it**:
```bash
streamlit run sales_dashboard.py
```

---

## 5. Advanced Features

### 5.1 Caching (@st.cache_data)
**Πρόβλημα**: Κάθε φορά που αλλάζετε ένα filter, το app φορτώνει ξανά τα δεδομένα.

**Λύση**: Caching!
```python
@st.cache_data  # Φορτώνει μόνο μία φορά!
def load_data():
    df = pd.read_excel('Sample-Superstore.xlsx')
    return df

df = load_data()  # Instant στις επόμενες φορές
```

---

### 5.2 Session State (Persistent Variables)
```python
import streamlit as st

# Initialize session state
if 'counter' not in st.session_state:
    st.session_state.counter = 0

# Increment button
if st.button("Increment"):
    st.session_state.counter += 1

st.write(f"Counter: {st.session_state.counter}")
```

**Use case**: Persist user selections across pages

---

### 5.3 Progress Bar & Spinner
```python
import streamlit as st
import time

# Progress bar
progress_bar = st.progress(0)
for i in range(100):
    time.sleep(0.01)
    progress_bar.progress(i + 1)

# Spinner
with st.spinner("Loading data..."):
    time.sleep(2)
st.success("Done!")
```

---

### 5.4 Download Button
```python
import streamlit as st
import pandas as pd

df = pd.read_excel('Sample-Superstore.xlsx')

# Download CSV
csv = df.to_csv(index=False).encode('utf-8')
st.download_button(
    label="Download data as CSV",
    data=csv,
    file_name='sales_data.csv',
    mime='text/csv'
)

# Download Excel
from io import BytesIO
buffer = BytesIO()
with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
    df.to_excel(writer, index=False)
st.download_button(
    label="Download data as Excel",
    data=buffer.getvalue(),
    file_name='sales_data.xlsx',
    mime='application/vnd.ms-excel'
)
```

---

### 5.5 Multiple Pages
**Structure**:
```
my_dashboard/
├── app.py                 # Main page
├── pages/
│   ├── 1_Overview.py
│   ├── 2_Analysis.py
│   └── 3_Settings.py
└── Sample-Superstore.xlsx
```

**app.py**:
```python
import streamlit as st

st.set_page_config(page_title="Multi-Page App", layout="wide")
st.title("🏠 Home Page")
st.write("Welcome to the dashboard!")
```

**pages/1_Overview.py**:
```python
import streamlit as st
st.title("📊 Overview")
# Charts here...
```

**Run**:
```bash
streamlit run app.py
```

Sidebar θα έχει αυτόματα navigation για όλες τις σελίδες! 🎉

---

## 6. Deployment Options

### Option 1: Local (για testing)
```bash
streamlit run app.py
```
Opens at `http://localhost:8501`

---

### Option 2: Network (για teammates)
```bash
streamlit run app.py --server.address 0.0.0.0 --server.port 8501
```
Teammates μπορούν να δουν στο `http://YOUR_IP:8501`

---

### Option 3: Streamlit Community Cloud (FREE!)

**Βήματα**:
1. Ανεβάστε το code στο GitHub:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git push origin main
   ```

2. Πηγαίνετε στο https://share.streamlit.io

3. Click "New app" → Connect GitHub repo → Deploy!

**Result**: Public URL (π.χ. `https://yourname-sales-dashboard.streamlit.app`)

**Requirements**:
- Δημιουργήστε `requirements.txt`:
  ```
  streamlit
  pandas
  plotly
  openpyxl
  ```

---

## 7. Best Practices

### ✅ DO
1. **Use st.cache_data**: Για γρήγορο loading
2. **Clear layout**: Use columns, expanders, markdown separators (`---`)
3. **Responsive**: Test σε διαφορετικά screen sizes
4. **Informative labels**: "Total Sales ($M)" > "Sales"
5. **Loading indicators**: Use `st.spinner` για slow operations

### ❌ DON'T
1. **Too many filters**: Κρατήστε το simple
2. **Cluttered layout**: White space is good!
3. **No caching**: App θα είναι αργό
4. **Hardcoded paths**: Use relative paths

---

## 8. Troubleshooting

### Issue 1: "streamlit: command not found"
```bash
# Solution:
uv pip install streamlit
# Or:
python -m streamlit run app.py
```

### Issue 2: Port 8501 already in use
```bash
# Solution: Use different port
streamlit run app.py --server.port 8502
```

### Issue 3: Changes δεν εμφανίζονται
- Click "Rerun" στο app
- Ή: Always rerun → Settings → "Rerun on save"

### Issue 4: Slow performance
```python
# Use caching!
@st.cache_data
def load_data():
    return pd.read_excel('data.xlsx')
```

---

## 9. Hands-On Lab: Portfolio-Ready Dashboard

### Assignment: "Executive Sales Dashboard"

**Στόχος**: Δημιουργήστε ένα professional dashboard που μπορείτε να προσθέσετε στο portfolio σας.

**Requirements**:
1. **Page config**: Custom title, icon, wide layout
2. **Sidebar filters**:
   - Year (dropdown)
   - Category (multiselect)
   - Date range (date inputs)
3. **KPIs row**: 4 metrics (Sales, Profit, Orders, Avg Order Value)
4. **Charts** (minimum 4):
   - Sales by Category (bar)
   - Sales by Region (pie)
   - Monthly trend (line)
   - Top 10 Products (horizontal bar)
5. **Interactivity**: Όλα τα charts update όταν αλλάζουν τα filters
6. **Data export**: Download button για filtered data
7. **Professional styling**: Titles, markdown, layout

**Bonus** (+10%):
- Multiple pages (Overview, Details, Insights)
- Custom theme (dark mode)
- Animated chart

**Starter Code**:
```python
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Sales Dashboard", layout="wide", page_icon="📊")

@st.cache_data
def load_data():
    df = pd.read_excel('Sample-Superstore.xlsx')
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    return df

df = load_data()

# TODO: Add your code here

st.title("📊 Executive Sales Dashboard")
st.markdown("---")

# KPIs
col1, col2, col3, col4 = st.columns(4)
# TODO: Add metrics

# Charts
# TODO: Add charts

# Data table
# TODO: Add table
```

---

## 10. Real-World Examples

### Example 1: Marketing Campaign Dashboard
```python
import streamlit as st
import plotly.express as px

st.title("📧 Marketing Campaign Performance")

# Filters
campaign = st.sidebar.selectbox("Campaign", ["Email", "Social", "PPC"])
date_range = st.sidebar.date_input("Date Range", [])

# KPIs
col1, col2, col3 = st.columns(3)
col1.metric("Impressions", "1.2M", "+15%")
col2.metric("Clicks", "45K", "+8%")
col3.metric("Conversions", "3.2K", "+12%")

# Funnel chart
funnel_data = {'Stage': ['Impressions', 'Clicks', 'Conversions'],
               'Count': [1200000, 45000, 3200]}
fig = px.funnel(funnel_data, x='Count', y='Stage')
st.plotly_chart(fig, use_container_width=True)
```

---

### Example 2: Inventory Management
```python
import streamlit as st

st.title("📦 Inventory Dashboard")

# Alerts
low_stock = 15  # Example
if low_stock > 0:
    st.warning(f"⚠️ {low_stock} products are low on stock!")

# Stock levels
col1, col2 = st.columns(2)
with col1:
    st.metric("Total SKUs", "1,234")
    st.metric("In Stock", "1,150")

with col2:
    st.metric("Out of Stock", "84", "-5")
    st.metric("Reorder Needed", "15", "+3")
```

---

## 11. Comparison: Streamlit vs Other Tools

### Build a Sales Dashboard

| Tool | Time to Build | Customization | Deployment | Cost |
|---|---|---|---|---|
| **Streamlit** | 2 hours | High | Easy (free cloud) | $0 |
| **Tableau** | 1 hour | Medium | Easy | $70/month |
| **Power BI** | 1.5 hours | Medium | Medium | $10-$20/month |
| **Custom (Flask + JS)** | 2-3 days | Very High | Hard | $0 (but time = $$) |

**Winner**: Streamlit για Business Analysts που θέλουν custom solutions γρήγορα!

---

## 12. Ασκήσεις Αυτο-Αξιολόγησης

### Level 1: Basic
1. Δημιουργήστε Streamlit app που εμφανίζει "Hello World" και ένα slider
2. Προσθέστε sidebar με 2 filters (category, region)
3. Εμφανίστε DataFrame με τα filtered δεδομένα

### Level 2: Intermediate
4. Προσθέστε 3 KPI metrics (Sales, Profit, Orders)
5. Δημιουργήστε 2 charts (bar + line) που update με τα filters
6. Προσθέστε download button για CSV export

### Level 3: Advanced
7. Δημιουργήστε multi-page app (3 pages)
8. Προσθέστε custom theme (dark mode)
9. Deploy στο Streamlit Cloud

---

## Πηγές & Περαιτέρω Μελέτη

### Documentation
- [Streamlit Docs](https://docs.streamlit.io)
- [Streamlit Cheat Sheet](https://docs.streamlit.io/library/cheatsheet)
- [Streamlit Gallery](https://streamlit.io/gallery)

### Tutorials
- "Build a Data Science Web App" - Streamlit (YouTube)
- "Streamlit for Data Science" - DataCamp

### Community
- [Streamlit Forum](https://discuss.streamlit.io)
- [Streamlit GitHub](https://github.com/streamlit/streamlit)

---

## Προετοιμασία για την Επόμενη Εβδομάδα

### Εβδομάδα 10: Προηγμένα Dashboards για Decision Making
Θα μάθουμε:
- Multi-page dashboards (Overview, Details, Insights)
- Advanced filters που αλληλεπιδρούν
- Drill-down functionality
- Executive-level reporting

### To-Do
1. Ολοκληρώστε το portfolio dashboard
2. Deploy στο Streamlit Cloud
3. Εξασκηθείτε με layouts και widgets

---

**Καλή Επιτυχία!** 🚀

Για ερωτήσεις: eClass Forum ή hagyropoulos@unipi.gr
