# CLAUDE.md - Business Analytics Python Course Repository

## Repository Overview

This repository supports the **Business Analytics (Επιχειρηματική Αναλυτική)** course at the University of Piraeus, Master's Program in Economic and Business Strategy (ΜΠΣ Οικονομική και Επιχειρησιακή Στρατηγική).

**Course Code**: OEP488
**Instructor**: Prof. Charalampos Agiropoulos
**Academic Year**: 2025-26
**Duration**: 11 weeks (33 hours total)

### Course Objectives

Students learn to:

- Apply Business Analytics principles (Descriptive, Diagnostic, Predictive, Prescriptive)
- Create professional dashboards with Tableau
- Manipulate data using Python/Pandas
- Build interactive web dashboards with Streamlit
- Select appropriate analytical tools for different business problems

### Course Structure

**Part A (Weeks 1-6)**: Tableau & Foundations

- Introduction to Business Analytics, Big Data, AI, Industry 4.0
- Tableau Public for data visualization
- Descriptive and Diagnostic Analytics
- Interactive dashboards and geographic visualizations

**Part B (Weeks 7-11)**: Python & Custom Dashboards

- Python fundamentals for data analysis
- Interactive charts with Plotly
- Web dashboards with Streamlit
- Executive-level multi-page dashboards
- Professional branding and deployment

---

## Technology Stack

### Required Software (All Free)

- **Tableau Public**: https://public.tableau.com
- **Python**: 3.11+ (https://www.python.org)
- **VS Code**: https://code.visualstudio.com
  - Extensions: Python, Jupyter, Pylance
- **Package Manager**: `uv` (recommended) or `pip`

### Core Python Libraries

```python
pandas      # Data manipulation
plotly      # Interactive visualizations
streamlit   # Web dashboard framework
numpy       # Numerical computations
```

### Dataset

**Online Retail Dataset** (UK e-commerce)

- **Source**: UCI ML Repository
- **URL**: http://archive.ics.uci.edu/ml/datasets/online+retail
- **Size**: 541,910 records
- **Format**: Excel/CSV
- **Content**: Transaction data from online retail store

---

## Expected Repository Structure

When working with students on their projects, expect or help create this structure:

```
ba_python_lessons/
├── README.md                 # Project overview
├── syllabus.pdf             # Course syllabus
├── CLAUDE.md                # This file - AI assistant guidelines
│
├── data/                    # Data directory (add to .gitignore if large)
│   ├── raw/                 # Original datasets
│   │   └── online_retail.xlsx
│   ├── processed/           # Cleaned/transformed data
│   │   └── retail_clean.csv
│   └── README.md            # Data documentation
│
├── notebooks/               # Jupyter notebooks for exploration
│   ├── 01_data_exploration.ipynb
│   ├── 02_descriptive_analytics.ipynb
│   └── 03_visualizations.ipynb
│
├── src/                     # Source code for Streamlit apps
│   ├── __init__.py
│   ├── app.py               # Main Streamlit application
│   ├── config.py            # Configuration settings
│   ├── data_loader.py       # Data loading utilities
│   ├── visualizations.py    # Chart creation functions
│   └── utils.py             # Helper functions
│
├── pages/                   # Multi-page Streamlit apps
│   ├── 01_Overview.py       # Executive overview page
│   ├── 02_Details.py        # Detailed analytics page
│   └── 03_Insights.py       # Key insights page
│
├── assets/                  # Static files
│   ├── logo.png             # Company/project logo
│   ├── styles.css           # Custom CSS
│   └── images/              # Screenshots, documentation images
│
├── tests/                   # Unit tests (optional)
│   └── test_data_loader.py
│
├── requirements.txt         # Python dependencies
├── .gitignore              # Git ignore file
└── README.md               # Technical documentation
```

---

## Development Conventions

### File Naming

- **Python files**: Use `snake_case.py`
- **Notebooks**: Use numbered prefixes: `01_descriptive_name.ipynb`
- **Data files**: Descriptive names with clear provenance
- **Constants**: Use `UPPER_SNAKE_CASE` in Python

### Code Style

Follow PEP 8 guidelines:

- 4 spaces for indentation (no tabs)
- Maximum line length: 88 characters (Black formatter default)
- Docstrings for all functions and classes
- Type hints encouraged for function signatures

```python
def calculate_revenue(df: pd.DataFrame, year: int) -> float:
    """
    Calculate total revenue for a specific year.

    Args:
        df: DataFrame containing sales data
        year: Year to filter (e.g., 2025)

    Returns:
        Total revenue as float
    """
    filtered = df[df['Year'] == year]
    return filtered['Revenue'].sum()
```

### Git Commit Messages

Use clear, descriptive commit messages:

```
✅ Good:
- "Add customer segmentation analysis"
- "Fix data loading error for missing values"
- "Implement interactive sales dashboard"

❌ Avoid:
- "Update"
- "Fix bug"
- "Changes"
```

---

## Streamlit Development Guidelines

### Application Structure

**Single-page app**:

```python
# src/app.py
import streamlit as st
import pandas as pd
from data_loader import load_data
from visualizations import create_sales_chart

# Page configuration
st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# Load data with caching
@st.cache_data
def get_data():
    return load_data('data/processed/retail_clean.csv')

# Main app
def main():
    st.title("📊 Sales Performance Dashboard")

    df = get_data()

    # Sidebar filters
    with st.sidebar:
        st.header("Filters")
        year = st.selectbox("Year", df['Year'].unique())

    # Main content
    filtered_df = df[df['Year'] == year]
    fig = create_sales_chart(filtered_df)
    st.plotly_chart(fig, use_container_width=True)

if __name__ == "__main__":
    main()
```

**Multi-page app**:

- Use `pages/` directory
- Files named with numeric prefixes (01*, 02*)
- Each page is a separate Python file
- Shared functions in `src/` directory

### Best Practices

1. **Use caching**: Always cache data loading and expensive computations

   ```python
   @st.cache_data
   def load_data(filepath):
       return pd.read_csv(filepath)
   ```

2. **Responsive layouts**: Use columns for better organization

   ```python
   col1, col2, col3 = st.columns(3)
   with col1:
       st.metric("Total Revenue", "€1.2M", "+15%")
   ```

3. **Error handling**: Provide user-friendly error messages

   ```python
   try:
       df = pd.read_csv(filepath)
   except FileNotFoundError:
       st.error("❌ Data file not found. Please check the path.")
       st.stop()
   ```

4. **Loading states**: Show progress for long operations
   ```python
   with st.spinner("Loading data..."):
       df = load_large_dataset()
   ```

---

## Data Analysis Patterns

### Common Analytics Tasks

1. **Descriptive Analytics**

   - Summary statistics (mean, median, mode)
   - Distribution analysis
   - Trend identification
   - KPI calculation

2. **Diagnostic Analytics**

   - Correlation analysis
   - Cohort analysis
   - Customer segmentation
   - Root cause analysis

3. **Predictive Analytics**
   - Time series forecasting
   - Trend lines
   - Seasonality detection
   - Simple regression

### Typical Metrics for Retail Dataset

```python
# Revenue metrics
total_revenue = df['Quantity'] * df['UnitPrice']
avg_order_value = total_revenue.mean()
monthly_revenue = df.groupby('Month')['Revenue'].sum()

# Customer metrics
unique_customers = df['CustomerID'].nunique()
repeat_rate = df.groupby('CustomerID').size()
customer_lifetime_value = df.groupby('CustomerID')['Revenue'].sum()

# Product metrics
top_products = df.groupby('Description')['Quantity'].sum().nlargest(10)
product_diversity = df['StockCode'].nunique()
```

---

## Visualization Guidelines

### Chart Selection

- **Bar charts**: Comparing categories (top products, regional sales)
- **Line charts**: Trends over time (monthly revenue, growth rates)
- **Scatter plots**: Relationships between variables (price vs. quantity)
- **Pie/Donut charts**: Composition (market share) - use sparingly
- **Heatmaps**: Correlations, time-based patterns (day-hour sales)
- **Maps**: Geographic distributions (sales by country)

### Plotly Best Practices

```python
import plotly.express as px
import plotly.graph_objects as go

# Use templates for consistent styling
fig = px.bar(df, x='Month', y='Revenue',
             template='plotly_white',
             color_discrete_sequence=['#1f77b4'])

# Add interactivity
fig.update_traces(hovertemplate='<b>%{x}</b><br>Revenue: €%{y:,.0f}')

# Responsive sizing
fig.update_layout(
    title='Monthly Revenue Trend',
    height=400,
    margin=dict(l=20, r=20, t=40, b=20)
)
```

### Color Schemes

Use professional, accessible color palettes:

- **Primary**: Blues and grays for business context
- **Diverging**: Red-Yellow-Green for performance metrics
- **Categorical**: Distinct colors for different categories
- **Accessibility**: Ensure sufficient contrast (WCAG AA)

---

## Documentation Requirements

### README.md Structure

Every project should include:

```markdown
# Project Title

## Business Problem

[Clear description of the problem being solved]

## Dataset

- Source: [UCI ML Repository / Custom]
- Size: [Number of records]
- Period: [Date range]
- Key variables: [List main columns]

## Methodology

1. Data cleaning and preprocessing
2. Exploratory data analysis
3. Visualization design
4. Dashboard implementation

## Key Insights

- [Insight 1 with supporting metric]
- [Insight 2 with supporting metric]
- [Insight 3 with supporting metric]

## Technical Stack

- Python 3.11+
- Streamlit
- Pandas, Plotly

## Installation

\`\`\`bash

# Clone repository

git clone [repo-url]

# Install dependencies

pip install -r requirements.txt

# OR using uv (recommended)

uv pip install -r requirements.txt

# Run application

streamlit run src/app.py
\`\`\`

## Usage

[Instructions for using the dashboard]

## Demo

[Screenshots or link to deployed app]

## Authors

[Team members]
```

### Code Documentation

- **Docstrings**: Use Google or NumPy style
- **Inline comments**: Explain "why", not "what"
- **Type hints**: Include for function signatures
- **README per directory**: Explain purpose of directory contents

---

## Project Assessment Criteria

### Tableau Project (100%)

- **Analysis completeness** (35%): Comprehensive insights, multiple analytics types
- **Visualization quality** (30%): Professional design, clear communication
- **Functionality** (20%): Interactive features, filters, drill-down
- **Written report** (15%): Business problem, methodology, recommendations

### Python/Streamlit Project (100%)

- **Functionality** (30%): Works correctly, handles edge cases
- **Customization/Originality** (25%): Unique features, creative solutions
- **Code quality** (20%): Clean, organized, follows best practices
- **UX Design** (15%): Intuitive interface, responsive design
- **Documentation** (10%): Clear README, code comments, usage instructions

---

## Common Tasks for AI Assistants

### When helping students, prioritize:

1. **Data Exploration**

   - Help load and inspect datasets
   - Identify data quality issues (missing values, outliers)
   - Suggest relevant analytics based on data structure

2. **Code Organization**

   - Recommend modular structure (separate concerns)
   - Suggest appropriate file/directory organization
   - Encourage reusable functions

3. **Debugging**

   - Help interpret error messages
   - Check data types and formats
   - Validate data pipelines

4. **Visualization**

   - Recommend appropriate chart types
   - Help implement interactive features
   - Ensure professional appearance

5. **Documentation**

   - Generate docstrings and comments
   - Help write clear README files
   - Create meaningful commit messages

6. **Best Practices**
   - Suggest performance optimizations (caching, vectorization)
   - Encourage error handling
   - Promote code reusability

### Don't Do

- Write entire projects from scratch (students must learn)
- Over-complicate simple tasks
- Use advanced techniques not covered in course
- Ignore data quality issues

---

## Package Management with `uv`

The course uses `uv` as the recommended package manager (faster than pip):

```bash
# Install uv
pip install uv

# Create virtual environment
uv venv

# Activate virtual environment
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate

# Install dependencies
uv pip install pandas plotly streamlit numpy

# Generate requirements.txt
uv pip freeze > requirements.txt

# Install from requirements.txt
uv pip install -r requirements.txt
```

---

## Testing

While not required, encourage good practices:

```python
# tests/test_data_loader.py
import pytest
import pandas as pd
from src.data_loader import load_data, clean_data

def test_load_data():
    """Test data loading function."""
    df = load_data('data/raw/online_retail.xlsx')
    assert isinstance(df, pd.DataFrame)
    assert len(df) > 0

def test_clean_data():
    """Test data cleaning function."""
    df = pd.DataFrame({
        'Quantity': [1, -1, 100],
        'UnitPrice': [10.5, 20.0, -5.0]
    })
    clean_df = clean_data(df)
    assert (clean_df['Quantity'] > 0).all()
    assert (clean_df['UnitPrice'] > 0).all()
```

---

## Deployment Options

For showcasing projects:

1. **Streamlit Community Cloud** (Recommended)

   - Free hosting for public repositories
   - URL: https://streamlit.io/cloud
   - Automatic deployment from GitHub

2. **Render**

   - Free tier available
   - URL: https://render.com

3. **Heroku**

   - Free tier with limitations
   - Requires Procfile

4. **Local with sharing**
   - Run locally with `streamlit run`
   - Share via GitHub with setup instructions

---

## Resources

### Official Documentation

- **Streamlit**: https://docs.streamlit.io
- **Plotly**: https://plotly.com/python/
- **Pandas**: https://pandas.pydata.org/docs/
- **Tableau Public**: https://public.tableau.com/en-us/s/resources

### Course Materials

- **eClass**: https://eclass.unipi.gr/courses/OEP488/
- **Textbook**: "Visual Analytics with Tableau" by Alexander Loth
- **Python Reference**: "Python for Data Analysis" by Wes McKinney

### Useful Tools

- **Color Palettes**: https://coolors.co
- **Icons**: https://streamlit-emoji-shortcodes-streamlit-app-gwckff.streamlit.app/
- **Data Viz Best Practices**: https://www.storytellingwithdata.com/

---

## Contact Information

**Instructor**: Prof. Charalampos Agyropoulos
**Email**: hagyropoulos@unipi.gr
**Office Hours**: [TBA]
**Forum**: eClass forum for general questions

For technical issues (bugs, installation problems):

- Post on eClass forum with details (OS, error messages, screenshots)

---

## Career Pathways

Skills developed in this course prepare students for roles such as:

- Business Analyst
- Data Analyst
- BI Analyst
- Analytics Consultant
- Data Visualization Specialist
- Product/Marketing/Operations Analyst

---

## Version History

- **v1.0** (November 2025): Initial comprehensive guide
- **Last Updated**: November 14, 2025

---

## License

Educational materials for University of Piraeus course OEP488.

---

**Note for AI Assistants**: This repository is part of an educational course. When assisting students:

- Encourage learning and understanding over quick solutions
- Explain concepts and rationale behind recommendations
- Promote best practices from the beginning
- Help students develop professional-quality work
- Respect the assessment criteria and course objectives
