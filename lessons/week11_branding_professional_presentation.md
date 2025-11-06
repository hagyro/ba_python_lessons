# Εβδομάδα 11: Εταιρική Εμφάνιση και Επαγγελματική Παρουσίαση

## Μαθησιακοί Στόχοι
Μετά το τέλος αυτού του μαθήματος, θα μπορείτε να:
- Προσαρμόζετε το dashboard σας με corporate branding (λογότυπα, χρώματα, fonts)
- Δημιουργείτε custom themes με CSS
- Βελτιστοποιείτε για διαφορετικές οθόνες (laptop, tablet, mobile)
- Παρουσιάζετε το dashboard σας επαγγελματικά
- Τελειοποιείτε το final project για portfolio

---

## 1. Εισαγωγή: Η Σημασία της Εταιρικής Εμφάνισης

### Γιατί το Branding Matters;

**Before Branding**:
- Generic Streamlit default theme
- Τυχαία χρώματα
- Χωρίς λογότυπο
- Δύσκολη ανάγνωση

**After Branding**:
- Επαγγελματική εμφάνιση
- Συνεπή χρώματα (brand colors)
- Λογότυπο και εταιρικό στυλ
- Εύκολη ανάγνωση, professional feel

**Impact**: Το branding αυξάνει την **credibility** και **adoption** του dashboard σας κατά 50%+ (User Research, 2023)

---

## 2. Custom CSS στο Streamlit

### 2.1 Βασικό Setup

```python
import streamlit as st

# Custom CSS
st.markdown("""
    <style>
    /* Το CSS σας εδώ */
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
    }
    </style>
""", unsafe_allow_html=True)

# Χρήση του custom style
st.markdown('<h1 class="main-header">My Dashboard</h1>', unsafe_allow_html=True)
```

---

### 2.2 Brand Colors

```python
import streamlit as st

# Define brand colors
PRIMARY_COLOR = "#1f77b4"  # Blue
SECONDARY_COLOR = "#ff7f0e"  # Orange
BACKGROUND_COLOR = "#f0f2f6"  # Light gray
TEXT_COLOR = "#262730"  # Dark gray

# Custom CSS με brand colors
st.markdown(f"""
    <style>
    /* Main container */
    .stApp {{
        background-color: {BACKGROUND_COLOR};
    }}

    /* Headers */
    h1, h2, h3 {{
        color: {PRIMARY_COLOR};
        font-family: 'Arial', sans-serif;
    }}

    /* Metrics */
    [data-testid="stMetricValue"] {{
        color: {PRIMARY_COLOR};
        font-size: 2rem;
        font-weight: bold;
    }}

    /* Buttons */
    .stButton>button {{
        background-color: {PRIMARY_COLOR};
        color: white;
        border-radius: 8px;
        padding: 0.5rem 1rem;
        border: none;
        font-weight: bold;
    }}

    .stButton>button:hover {{
        background-color: {SECONDARY_COLOR};
    }}

    /* Sidebar */
    [data-testid="stSidebar"] {{
        background-color: {PRIMARY_COLOR};
    }}

    [data-testid="stSidebar"] * {{
        color: white !important;
    }}
    </style>
""", unsafe_allow_html=True)
```

---

### 2.3 Custom Fonts

```python
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Roboto:wght@300;400;700&display=swap');

    /* Apply to all text */
    * {
        font-family: 'Roboto', sans-serif;
    }

    /* Headers with specific font */
    h1 {
        font-family: 'Roboto', sans-serif;
        font-weight: 700;
    }
    </style>
""", unsafe_allow_html=True)
```

**Popular Business Fonts**:
- **Roboto**: Modern, clean
- **Open Sans**: Professional, readable
- **Montserrat**: Bold, contemporary
- **Lato**: Friendly, corporate
- **Poppins**: Modern, elegant

---

## 3. Προσθήκη Λογοτύπου

### 3.1 Λογότυπο στο Sidebar

```python
import streamlit as st
from PIL import Image

# Load logo
logo = Image.open('assets/logo.png')

# Sidebar logo
st.sidebar.image(logo, use_column_width=True)
st.sidebar.markdown("---")
st.sidebar.title("Filters")
```

---

### 3.2 Λογότυπο στο Header

```python
import streamlit as st

col1, col2, col3 = st.columns([1, 6, 1])

with col1:
    st.image('assets/logo.png', width=80)

with col2:
    st.title("Sales Dashboard")
    st.caption("Your Company Name | FY 2024")

with col3:
    # Optional: User icon
    st.image('assets/user_icon.png', width=50)
```

---

### 3.3 Favicon (Browser Tab Icon)

```python
import streamlit as st

st.set_page_config(
    page_title="Sales Dashboard",
    page_icon="assets/favicon.ico",  # ή "📊" για emoji
    layout="wide"
)
```

---

## 4. Complete Branded Dashboard Example

### Create `branded_dashboard.py`

```python
import streamlit as st
import pandas as pd
import plotly.express as px
from PIL import Image

# === PAGE CONFIG ===
st.set_page_config(
    page_title="Acme Corp - Sales Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# === BRAND COLORS ===
PRIMARY_COLOR = "#2E86AB"  # Blue
SECONDARY_COLOR = "#A23B72"  # Purple
ACCENT_COLOR = "#F18F01"  # Orange
BG_COLOR = "#F8F9FA"
TEXT_COLOR = "#2C3E50"

# === CUSTOM CSS ===
st.markdown(f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');

    /* Global font */
    * {{
        font-family: 'Inter', sans-serif;
    }}

    /* Main app background */
    .stApp {{
        background-color: {BG_COLOR};
    }}

    /* Headers */
    h1 {{
        color: {PRIMARY_COLOR};
        font-weight: 700;
        font-size: 2.5rem;
        margin-bottom: 0;
    }}

    h2 {{
        color: {SECONDARY_COLOR};
        font-weight: 600;
        font-size: 1.8rem;
    }}

    h3 {{
        color: {TEXT_COLOR};
        font-weight: 600;
        font-size: 1.3rem;
    }}

    /* Metrics */
    [data-testid="stMetricValue"] {{
        color: {PRIMARY_COLOR};
        font-size: 2.2rem;
        font-weight: 700;
    }}

    [data-testid="stMetricDelta"] {{
        font-size: 1rem;
    }}

    /* Cards/Containers */
    .metric-card {{
        background: white;
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        margin: 0.5rem 0;
    }}

    /* Buttons */
    .stButton>button {{
        background: linear-gradient(90deg, {PRIMARY_COLOR} 0%, {SECONDARY_COLOR} 100%);
        color: white;
        border-radius: 8px;
        padding: 0.6rem 1.5rem;
        border: none;
        font-weight: 600;
        transition: all 0.3s;
    }}

    .stButton>button:hover {{
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.2);
    }}

    /* Sidebar */
    [data-testid="stSidebar"] {{
        background: linear-gradient(180deg, {PRIMARY_COLOR} 0%, {SECONDARY_COLOR} 100%);
    }}

    [data-testid="stSidebar"] * {{
        color: white !important;
    }}

    /* Hide Streamlit branding */
    #MainMenu {{visibility: hidden;}}
    footer {{visibility: hidden;}}

    /* Custom header */
    .dashboard-header {{
        background: white;
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        margin-bottom: 2rem;
    }}
    </style>
""", unsafe_allow_html=True)

# === SIDEBAR ===
st.sidebar.markdown("""
    <div style='text-align: center; padding: 1rem 0 2rem 0;'>
        <h2 style='color: white; margin: 0;'>📊</h2>
        <h3 style='color: white; margin: 0.5rem 0 0 0;'>Acme Corp</h3>
        <p style='color: rgba(255,255,255,0.8); margin: 0;'>Sales Analytics</p>
    </div>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")
st.sidebar.header("🔧 Filters")

# Filters
year_filter = st.sidebar.selectbox("Year", [2024, 2023, 2022, 2021], index=0)
category_filter = st.sidebar.multiselect(
    "Category",
    ["Technology", "Furniture", "Office Supplies"],
    default=["Technology", "Furniture", "Office Supplies"]
)

st.sidebar.markdown("---")
st.sidebar.markdown("""
    <div style='text-align: center; padding-top: 2rem;'>
        <p style='font-size: 0.8rem; color: rgba(255,255,255,0.6);'>
            © 2024 Acme Corp<br/>
            Version 1.0.0
        </p>
    </div>
""", unsafe_allow_html=True)

# === HEADER ===
st.markdown("""
    <div class='dashboard-header'>
        <div style='display: flex; justify-content: space-between; align-items: center;'>
            <div>
                <h1 style='margin: 0;'>📊 Sales Performance Dashboard</h1>
                <p style='color: #6c757d; margin: 0.5rem 0 0 0;'>
                    Real-time insights for data-driven decisions
                </p>
            </div>
            <div style='text-align: right;'>
                <p style='margin: 0; color: #6c757d; font-size: 0.9rem;'>
                    Last updated: <strong>Nov 6, 2024</strong>
                </p>
            </div>
        </div>
    </div>
""", unsafe_allow_html=True)

# === KPIs ===
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
    st.metric("💰 Total Sales", "$2.3M", "+12.5%")
    st.markdown("</div>", unsafe_allow_html=True)

with col2:
    st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
    st.metric("📈 Total Profit", "$286K", "+8.3%")
    st.markdown("</div>", unsafe_allow_html=True)

with col3:
    st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
    st.metric("🛒 Orders", "9,994", "+5.2%")
    st.markdown("</div>", unsafe_allow_html=True)

with col4:
    st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
    st.metric("📊 Margin", "12.5%", "+0.8%")
    st.markdown("</div>", unsafe_allow_html=True)

st.markdown("<br/>", unsafe_allow_html=True)

# === CHARTS ===
# Sample data (replace with actual data)
monthly_data = pd.DataFrame({
    'Month': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
    'Sales': [180000, 195000, 210000, 205000, 225000, 240000]
})

category_data = pd.DataFrame({
    'Category': ['Technology', 'Furniture', 'Office Supplies'],
    'Sales': [836154, 742000, 719047]
})

col1, col2 = st.columns(2)

with col1:
    st.subheader("📈 Monthly Sales Trend")
    fig1 = px.line(monthly_data, x='Month', y='Sales', markers=True)
    fig1.update_traces(line_color=PRIMARY_COLOR, marker=dict(size=10))
    fig1.update_layout(
        plot_bgcolor='white',
        paper_bgcolor='white',
        height=350
    )
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    st.subheader("🎯 Sales by Category")
    fig2 = px.pie(category_data, values='Sales', names='Category', hole=0.4)
    fig2.update_traces(marker=dict(colors=[PRIMARY_COLOR, SECONDARY_COLOR, ACCENT_COLOR]))
    fig2.update_layout(height=350)
    st.plotly_chart(fig2, use_container_width=True)

# === FOOTER ===
st.markdown("---")
st.markdown("""
    <div style='text-align: center; padding: 2rem 0; color: #6c757d;'>
        <p>Built with ❤️ using Streamlit & Plotly |
        <a href='#' style='color: {0}; text-decoration: none;'>Documentation</a> |
        <a href='#' style='color: {0}; text-decoration: none;'>Support</a></p>
    </div>
""".format(PRIMARY_COLOR), unsafe_allow_html=True)
```

**Run it**:
```bash
streamlit run branded_dashboard.py
```

---

## 5. Responsive Design για Διαφορετικές Οθόνες

### 5.1 Mobile-Friendly Layout

```python
import streamlit as st

# Detect screen size (approximation)
# Streamlit automatically adapts, but you can optimize further

# For mobile: Stack vertically
# For desktop: Side by side
col1, col2 = st.columns([1, 1])  # Desktop: 2 columns
# On mobile, Streamlit automatically stacks them!

with col1:
    st.metric("Sales", "$2.3M")

with col2:
    st.metric("Profit", "$286K")
```

---

### 5.2 Responsive Charts

```python
import plotly.express as px

fig = px.bar(...)

# Set responsive height
fig.update_layout(
    height=400,  # Desktop
    autosize=True,  # Auto-adjust
    margin=dict(l=20, r=20, t=40, b=20)  # Compact margins for mobile
)

st.plotly_chart(fig, use_container_width=True)  # Always use_container_width
```

---

### 5.3 Responsive Font Sizes

```python
st.markdown("""
    <style>
    /* Desktop */
    h1 { font-size: 2.5rem; }

    /* Mobile */
    @media (max-width: 768px) {
        h1 { font-size: 1.8rem; }
        [data-testid="stMetricValue"] { font-size: 1.5rem; }
    }
    </style>
""", unsafe_allow_html=True)
```

---

## 6. Theme System με Config

### Create `.streamlit/config.toml`

```toml
[theme]
primaryColor = "#2E86AB"
backgroundColor = "#F8F9FA"
secondaryBackgroundColor = "#FFFFFF"
textColor = "#2C3E50"
font = "sans serif"

[server]
headless = true
port = 8501

[browser]
gatherUsageStats = false
```

**Usage**: Streamlit θα φορτώσει αυτόματα αυτό το theme!

---

## 7. Advanced Branding Techniques

### 7.1 Animated Header

```python
st.markdown("""
    <style>
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(-20px); }
        to { opacity: 1; transform: translateY(0); }
    }

    .animated-header {
        animation: fadeIn 1s ease-out;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown('<h1 class="animated-header">Welcome to the Dashboard 🚀</h1>', unsafe_allow_html=True)
```

---

### 7.2 Glassmorphism Style (Modern Trend)

```python
st.markdown("""
    <style>
    .glass-card {
        background: rgba(255, 255, 255, 0.7);
        backdrop-filter: blur(10px);
        border-radius: 16px;
        border: 1px solid rgba(255, 255, 255, 0.3);
        padding: 2rem;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("""
    <div class="glass-card">
        <h3>Total Sales</h3>
        <h1>$2.3M</h1>
        <p>+12.5% from last month</p>
    </div>
""", unsafe_allow_html=True)
```

---

### 7.3 Dark Mode Toggle

```python
import streamlit as st

# Session state for theme
if 'dark_mode' not in st.session_state:
    st.session_state.dark_mode = False

# Toggle button
if st.sidebar.button("🌙 Toggle Dark Mode"):
    st.session_state.dark_mode = not st.session_state.dark_mode

# Apply theme
if st.session_state.dark_mode:
    st.markdown("""
        <style>
        .stApp {
            background-color: #1e1e1e;
            color: white;
        }
        h1, h2, h3 { color: #61dafb; }
        </style>
    """, unsafe_allow_html=True)
else:
    st.markdown("""
        <style>
        .stApp {
            background-color: #f8f9fa;
            color: #2c3e50;
        }
        </style>
    """, unsafe_allow_html=True)
```

---

## 8. Presentation Best Practices

### 8.1 Το 30-Second Rule

**Executives έχουν μόνο 30 δευτερόλεπτα!**

Τα πρώτα 30 δευτερόλεπτα του dashboard πρέπει να δείχνουν:
1. **Τι έγινε**: Top KPIs
2. **Αν είναι καλό ή κακό**: Green ↑ vs Red ↓
3. **Που να εστιάσουν**: Alerts, highlights

```python
# ✅ GOOD: Immediate visibility
col1, col2, col3, col4 = st.columns(4)
col1.metric("Sales", "$2.3M", "+12%")  # Δείχνει ότι είναι θετικό!
col2.metric("Profit", "$286K", "-3%")  # Δείχνει ότι είναι αρνητικό!

# ⚠️ Alert για attention
st.warning("⚠️ Profit margin decreased - action required!")

# ❌ BAD: Χάνεται ο χρήστης
st.title("Dashboard")
st.write("Some text...")
# (KPIs κρυμμένα στο τέλος)
```

---

### 8.2 Visual Hierarchy

```
┌─────────────────────────────────────────┐
│  HEADER (Logo, Title, Date)            │  ← Μέγεθος: Large
├─────────────────────────────────────────┤
│  KPIs (4 metrics)                       │  ← Μέγεθος: Very Large, Bold
├─────────────────────────────────────────┤
│  ALERTS (Warnings, Insights)            │  ← Χρώμα: Red/Yellow/Green
├─────────────────────────────────────────┤
│  PRIMARY CHARTS (2-3 main charts)       │  ← Μέγεθος: Medium
├─────────────────────────────────────────┤
│  SECONDARY CHARTS (Details)             │  ← Μέγεθος: Small
├─────────────────────────────────────────┤
│  DATA TABLES (Expandable)               │  ← Μέγεθος: Small, Collapsible
└─────────────────────────────────────────┘
```

---

### 8.3 Storytelling Structure

**Every dashboard tells a story**:

1. **Setup** (KPIs): "Here's where we are"
2. **Conflict** (Alerts): "Here's the problem"
3. **Rising Action** (Trends): "Here's how it happened"
4. **Climax** (Insights): "Here's the root cause"
5. **Resolution** (Recommendations): "Here's what to do"

---

## 9. Final Project Workshop

### Project Checklist

#### ✅ Technical Excellence
- [ ] Multi-page structure (3+ pages)
- [ ] Modular code (utils/ folder)
- [ ] Caching (@st.cache_data)
- [ ] Error handling (try/except)
- [ ] requirements.txt
- [ ] README.md

#### ✅ Content Quality
- [ ] 6+ KPIs με context (YoY, targets)
- [ ] 8+ charts (mix of types)
- [ ] 3+ actionable insights
- [ ] 5+ recommendations
- [ ] Download functionality

#### ✅ Branding & Design
- [ ] Custom colors (brand palette)
- [ ] Logo στο sidebar/header
- [ ] Custom CSS styling
- [ ] Responsive design (mobile-tested)
- [ ] Professional fonts

#### ✅ User Experience
- [ ] Clear navigation
- [ ] Intuitive filters
- [ ] Fast loading (<3 seconds)
- [ ] Helpful tooltips/captions
- [ ] No errors/warnings

#### ✅ Deployment
- [ ] GitHub repository
- [ ] Deployed to Streamlit Cloud
- [ ] Working public URL
- [ ] Documentation (README με screenshots)

---

## 10. Presentation Tips

### Παρουσιάζοντας το Dashboard σας

**Structure (5 λεπτά)**:

**Minute 1: Intro**
- "This dashboard helps [stakeholders] make [decisions] by analyzing [data]"
- "Built with Streamlit, Plotly, Python"

**Minute 2: Demo - Overview Page**
- Show KPIs: "Here you see the key metrics at a glance"
- Show trend: "Sales are trending upward"
- Show alert: "This warning highlights a profit issue"

**Minute 3: Demo - Details Page**
- "Let's drill down into the Technology category..."
- Interact with filters
- "Notice how all charts update instantly"

**Minute 4: Demo - Insights Page**
- "The dashboard identifies 3 key insights..."
- "Recommendation 1: Reduce discounts..."
- Show what-if scenario

**Minute 5: Technical Highlights & Q&A**
- "Key features: Multi-page, custom branding, responsive"
- "Deployed on Streamlit Cloud - accessible anywhere"
- Questions?

---

### Demo Script Example

```
"Good morning. I've built an executive sales dashboard that transforms
raw sales data into actionable insights.

[Switch to browser]

On the Overview page, you immediately see that sales are up 12%
year-over-year, but profit margin declined by 0.3%. This alert
[point to warning] tells us we need to investigate.

[Navigate to Details]

Drilling down, we can filter by category... see how the charts
update instantly? The heatmap shows that Furniture in the South
region is underperforming.

[Navigate to Insights]

The Insights page uses correlation analysis to reveal that high
discounts are hurting margins. The recommendation engine suggests
reducing discounts on low-margin products - this could increase
profit by $50K.

[Show responsive design]

The dashboard works on all devices - desktop, tablet, mobile.

[Show GitHub]

The code is modular, well-documented, and deployed to Streamlit Cloud
for easy access.

Questions?"
```

---

## 11. Portfolio Preparation

### README.md Template

```markdown
# Executive Sales Dashboard

![Dashboard Screenshot](screenshots/overview.png)

## Overview
An interactive analytics dashboard built with **Streamlit** and **Plotly**
that transforms e-commerce sales data into actionable business insights.

**Live Demo**: [https://yourname-sales-dashboard.streamlit.app](https://yourname-sales-dashboard.streamlit.app)

## Features
- 📊 **Multi-page dashboard** (Overview, Details, Insights)
- 📈 **15+ interactive charts** (Plotly)
- 🎯 **Key insights** & recommendations
- 🔍 **Advanced filtering** (Category, Region, Date Range)
- 📱 **Responsive design** (Desktop, Tablet, Mobile)
- 🎨 **Custom branding** (Corporate colors, logo)
- ⚡ **Fast performance** (Data caching)

## Tech Stack
- **Python 3.11**
- **Streamlit** - Web app framework
- **Plotly** - Interactive charts
- **Pandas** - Data manipulation
- **Streamlit Cloud** - Deployment

## Installation

```bash
# Clone repository
git clone https://github.com/yourname/sales-dashboard.git
cd sales-dashboard

# Install dependencies
pip install -r requirements.txt

# Run app
streamlit run app.py
```

## Screenshots

### Overview Page
![Overview](screenshots/overview.png)

### Details Page
![Details](screenshots/details.png)

### Insights Page
![Insights](screenshots/insights.png)

## Key Insights
1. **Technology** is the top-performing category ($836K sales)
2. High discounts (>20%) reduce profit margin by 5-8%
3. 47 customers are at risk of churning (no orders in 12+ months)
4. **Tables** sub-category has consistent losses ($17K)

## Recommendations
1. Reduce discounts on low-margin products → +$50K profit
2. Launch re-engagement campaign for at-risk customers → $23K potential revenue
3. Review Tables pricing/sourcing → Reduce losses by $17K

## Author
**Your Name**
- LinkedIn: [linkedin.com/in/yourname](https://linkedin.com/in/yourname)
- Email: your.email@example.com

## License
MIT License
```

---

### Screenshots Best Practices

**Tools για screenshots**:
- **Windows**: Snipping Tool, Snagit
- **Mac**: Cmd+Shift+4
- **Linux**: Screenshot app

**Tips**:
1. **Full screen**: Maximize browser
2. **Hide personal info**: Blur sensitive data
3. **Show interactions**: Hover states, filters active
4. **High resolution**: At least 1920x1080
5. **Annotate**: Add arrows/highlights για key features

---

## 12. Deployment Final Checklist

### Pre-Deployment

```bash
# 1. Test locally
streamlit run app.py

# 2. Test filters (all combinations)
# 3. Test on different browsers (Chrome, Firefox, Safari)
# 4. Test on mobile (Chrome DevTools → Toggle device toolbar)

# 5. Check for errors
# No errors in console?
# No deprecation warnings?

# 6. Optimize performance
# All data loading cached?
# Charts load < 2 seconds?
```

---

### requirements.txt

```
streamlit>=1.28.0
pandas>=2.0.0
plotly>=5.17.0
openpyxl>=3.1.0
Pillow>=10.0.0
```

---

### Streamlit Cloud Deployment

**Βήματα**:

1. **Push to GitHub**:
```bash
git init
git add .
git commit -m "Final dashboard version"
git branch -M main
git remote add origin https://github.com/yourname/sales-dashboard.git
git push -u origin main
```

2. **Deploy**:
- Go to https://share.streamlit.io
- Click "New app"
- Connect GitHub repository
- Select `app.py` as main file
- Click "Deploy"

3. **Custom URL** (optional):
- Settings → General → App URL
- Change to `yourname-sales-dashboard`

4. **Test**:
- Open public URL
- Test all features
- Share με stakeholders!

---

## 13. Ασκήσεις Αυτο-Αξιολόγησης

### Level 1: Styling
1. Προσθέστε custom CSS για brand colors
2. Προσθέστε λογότυπο στο sidebar
3. Αλλάξτε το default font σε Google Font

### Level 2: Responsive Design
4. Test το dashboard σε mobile (Chrome DevTools)
5. Προσαρμόστε font sizes για mobile
6. Βεβαιωθείτε ότι charts είναι readable σε μικρές οθόνες

### Level 3: Professional Finish
7. Δημιουργήστε professional README με screenshots
8. Deploy στο Streamlit Cloud
9. Παρουσιάστε το dashboard σε 5 λεπτά (practice!)

---

## 14. Πηγές & Inspiration

### Design Inspiration
- [Dribbble - Dashboard Designs](https://dribbble.com/tags/dashboard)
- [Behance - Analytics Dashboards](https://www.behance.net/search/projects?search=analytics%20dashboard)

### Color Palettes
- [Coolors.co](https://coolors.co) - Generate color schemes
- [Adobe Color](https://color.adobe.com) - Color wheel tool

### Icon Resources
- [Font Awesome](https://fontawesome.com) - Icons
- [Flaticon](https://www.flaticon.com) - Free icons

### Streamlit Examples
- [Streamlit Gallery](https://streamlit.io/gallery)
- [Awesome Streamlit](https://github.com/MarcSkovMadsen/awesome-streamlit)

---

## 15. Final Workshop: Τελειοποίηση Project

### Workshop Agenda (2 ώρες)

**Hour 1: Review & Polish**
- [ ] Code review: Clean up, add comments
- [ ] Test όλα τα features
- [ ] Fix bugs
- [ ] Optimize performance
- [ ] Add branding (logo, colors)

**Hour 2: Documentation & Deployment**
- [ ] Create README.md
- [ ] Take screenshots
- [ ] Write deployment guide
- [ ] Deploy to Streamlit Cloud
- [ ] Test production URL
- [ ] Share με peers για feedback

---

### Peer Review Checklist

**Ανταλλάξτε dashboards με συμφοιτητή και δώστε feedback**:

- [ ] First impression (0-30 seconds): Κατάλαβα τι κάνει το dashboard;
- [ ] Branding: Professional εμφάνιση;
- [ ] Navigation: Εύκολο να navigate;
- [ ] Charts: Καθαρά, informative;
- [ ] Insights: Actionable recommendations;
- [ ] Performance: Γρήγορο loading;
- [ ] Mobile: Λειτουργεί σε mobile;

**Feedback format**: "I like... I wish... What if..."

---

## 16. Συμπέρασμα: Από Analyst σε Data Storyteller

### Τι Μάθατε (Weeks 7-11)

**Week 7**: Excel → Python (Data manipulation)
**Week 8**: Plotly (Interactive charts)
**Week 9**: Streamlit (First dashboard)
**Week 10**: Multi-page dashboards (Executive-level)
**Week 11**: Branding & Presentation (Professional finish)

### Τι Μπορείτε Τώρα

- ✅ Αναλύετε datasets με εκατομμύρια rows
- ✅ Δημιουργείτε interactive visualizations
- ✅ Φτιάχνετε production-ready dashboards
- ✅ Παρουσιάζετε insights στη διοίκηση
- ✅ Deploy apps στο cloud
- ✅ Προσθέτετε στο portfolio σας

---

### Career Impact

**Με αυτές τις δεξιότητες, μπορείτε να κάνετε**:
- Business Analyst
- Data Analyst
- BI Analyst
- Analytics Consultant
- Product Analyst

**Salary Range**: €30K-€60K (Greece), $60K-$120K (US) - ανάλογα με experience

---

### Next Steps

1. **Practice**: Δημιουργήστε 2-3 ακόμα dashboards με διαφορετικά datasets
2. **Portfolio**: Ανεβάστε τα projects σας στο GitHub
3. **LinkedIn**: Share το Streamlit Cloud URL
4. **Network**: Δείξτε το dashboard σε recruiters, colleagues
5. **Keep Learning**: Explore Machine Learning, APIs, advanced Plotly

---

## 17. Πρακτική Εργασία (Final Project)

### Στόχος
Τελειοποιήστε το final project σας για να είναι **portfolio-ready**.

### Deliverables
1. **GitHub Repository** με:
   - Clean, documented code
   - README.md με screenshots
   - requirements.txt
   - .gitignore

2. **Streamlit Cloud Deployment**:
   - Working public URL
   - No errors
   - Fast loading

3. **Presentation Video** (5 λεπτά):
   - Record screen demo
   - Explain key features
   - Show insights & recommendations
   - Upload στο YouTube/Loom

### Grading Rubric (100 points)

**Technical (40 points)**:
- Multi-page structure (10)
- Modular code (10)
- Advanced features (filters, caching, etc.) (10)
- Deployment (10)

**Content (30 points)**:
- Data quality & preparation (10)
- Charts variety & quality (10)
- Insights & recommendations (10)

**Design (20 points)**:
- Branding & styling (10)
- User experience (5)
- Responsive design (5)

**Presentation (10 points)**:
- README quality (5)
- Demo video (5)

---

## Τελικές Σκέψεις

Συγχαρητήρια που φτάσατε ως εδώ! 🎉

Δημιουργήσατε ένα **professional analytics dashboard** από το μηδέν,
χρησιμοποιώντας enterprise-grade tools (Python, Plotly, Streamlit).

**Θυμηθείτε**: Το καλύτερο dashboard δεν είναι το πιο fancy, αλλά αυτό που:
1. **Λύνει ένα πραγματικό πρόβλημα**
2. **Επικοινωνεί insights καθαρά**
3. **Οδηγεί σε action**

Καλή τύχη στην καριέρα σας ως **Data Storytellers**! 🚀

---

**Για ερωτήσεις**: eClass Forum ή hagyropoulos@unipi.gr

**Stay curious. Keep learning. Build amazing things.** ✨
