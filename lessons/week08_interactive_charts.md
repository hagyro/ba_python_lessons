# Εβδομάδα 8: Διαδραστικά Γραφήματα με Plotly

## Μαθησιακοί Στόχοι
Μετά το τέλος αυτού του μαθήματος, θα μπορείτε να:
- Δημιουργείτε διαδραστικά charts με Plotly
- Προσθέτετε hover effects, zoom, filters
- Συγκρίνετε Plotly με Excel και Matplotlib charts
- Εξάγετε charts ως HTML για presentations
- Δημιουργείτε professional-looking visualizations

---

## 1. Εισαγωγή στο Plotly

### Τι είναι το Plotly;
**Plotly** είναι ένα Python library για δημιουργία **διαδραστικών** γραφημάτων που "ζωντανεύουν" με:
- **Hover effects**: Εμφάνιση τιμών όταν περνάτε το ποντίκι
- **Zoom**: Μεγέθυνση συγκεκριμένων περιοχών
- **Pan**: Μετακίνηση στο γράφημα
- **Click interactions**: Filters, selections
- **Animations**: Animated charts (π.χ. χρονοσειρές)

### Γιατί Plotly αντί για Excel/Matplotlib;

| Feature | Excel | Matplotlib | Plotly |
|---|---|---|---|
| **Interactive** | Όχι | Όχι | ✅ Ναι |
| **Hover info** | Περιορισμένο | Όχι | ✅ Ναι |
| **Zoom/Pan** | Περιορισμένο | Όχι | ✅ Ναι |
| **Export HTML** | Όχι | Όχι | ✅ Ναι |
| **Professional look** | Μέτριο | Μέτριο | ✅ Excellent |
| **Learning curve** | Easy | Medium | Medium |

**Bottom line**: Plotly charts είναι **presentation-ready** και εντυπωσιάζουν stakeholders!

---

## 2. Installation & Setup

### Installation
```bash
uv pip install plotly pandas openpyxl kaleido
```

**Libraries**:
- `plotly`: Το κύριο library
- `pandas`: Για data manipulation
- `openpyxl`: Για φόρτωση Excel files
- `kaleido`: Για export σε PNG/PDF (optional)

### Verification
```python
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

print(f"Plotly version: {px.__version__}")
```

---

## 3. Plotly Express vs Graph Objects

Το Plotly έχει 2 APIs:

### 3.1 Plotly Express (High-level, εύκολο)
```python
import plotly.express as px
import pandas as pd

# Load data
df = pd.read_excel('Sample-Superstore.xlsx')

# Ένα line chart με 1 γραμμή!
fig = px.bar(df.groupby('Category')['Sales'].sum().reset_index(),
             x='Category', y='Sales', title='Sales by Category')
fig.show()
```

**Χρήση**: Γρήγορα charts με λίγες γραμμές κώδικα

---

### 3.2 Graph Objects (Low-level, προηγμένο)
```python
import plotly.graph_objects as go

# Manual control
fig = go.Figure()
fig.add_trace(go.Bar(x=['A', 'B', 'C'], y=[10, 20, 15]))
fig.update_layout(title='Custom Chart')
fig.show()
```

**Χρήση**: Όταν θέλετε full control (custom styling, πολύπλοκα charts)

**Σύσταση**: Ξεκινήστε με **Plotly Express**, πηγαίνετε σε Graph Objects όταν χρειάζεται.

---

## 4. Βασικά Chart Types

### 4.1 Bar Chart (Ραβδόγραμμα)
```python
import plotly.express as px
import pandas as pd

df = pd.read_excel('Sample-Superstore.xlsx')

# Sales by Category
category_sales = df.groupby('Category')['Sales'].sum().reset_index()

fig = px.bar(category_sales,
             x='Category',
             y='Sales',
             title='Total Sales by Category',
             color='Category',  # Διαφορετικό χρώμα ανά category
             text='Sales')  # Show values on bars

# Format: Currency
fig.update_traces(texttemplate='$%{text:.2s}', textposition='outside')
fig.update_layout(yaxis_title='Sales ($)', xaxis_title='')

fig.show()
```

**Output**: Διαδραστικό bar chart με hover που δείχνει exact values!

---

### 4.2 Line Chart (Γραμμικό Διάγραμμα)
```python
import pandas as pd
import plotly.express as px

df = pd.read_excel('Sample-Superstore.xlsx')

# Προετοιμασία: Monthly Sales
df['Order Date'] = pd.to_datetime(df['Order Date'])
monthly_sales = df.groupby(df['Order Date'].dt.to_period('M'))['Sales'].sum().reset_index()
monthly_sales['Order Date'] = monthly_sales['Order Date'].astype(str)

# Line chart
fig = px.line(monthly_sales,
              x='Order Date',
              y='Sales',
              title='Monthly Sales Trend (2014-2017)',
              markers=True)  # Show data points

fig.update_layout(
    yaxis_title='Sales ($)',
    xaxis_title='Month',
    hovermode='x unified'  # Unified hover για όλες τις γραμμές
)

fig.show()
```

---

### 4.3 Pie Chart (Πίτα)
```python
import plotly.express as px
import pandas as pd

df = pd.read_excel('Sample-Superstore.xlsx')

# Sales percentage by Category
category_sales = df.groupby('Category')['Sales'].sum().reset_index()

fig = px.pie(category_sales,
             values='Sales',
             names='Category',
             title='Sales Distribution by Category',
             hole=0.4)  # Donut chart (optional)

# Show percentages
fig.update_traces(textposition='inside', textinfo='percent+label')

fig.show()
```

---

### 4.4 Scatter Plot (Διάγραμμα Διασποράς)
```python
import plotly.express as px
import pandas as pd

df = pd.read_excel('Sample-Superstore.xlsx')

# Scatter: Sales vs Profit (colored by Category)
fig = px.scatter(df,
                 x='Sales',
                 y='Profit',
                 color='Category',
                 size='Quantity',  # Bubble size = Quantity
                 hover_data=['Product Name', 'Region'],  # Extra info on hover
                 title='Sales vs Profit Analysis',
                 opacity=0.6)

fig.update_layout(
    xaxis_title='Sales ($)',
    yaxis_title='Profit ($)'
)

fig.show()
```

**Use case**: Εντοπισμός outliers, correlations

---

### 4.5 Box Plot (Κουτόγραμμα)
```python
import plotly.express as px
import pandas as pd

df = pd.read_excel('Sample-Superstore.xlsx')

# Profit distribution by Category
fig = px.box(df,
             x='Category',
             y='Profit',
             color='Category',
             title='Profit Distribution by Category',
             points='outliers')  # Show outliers

fig.show()
```

**Use case**: Εντοπισμός outliers, σύγκριση distributions

---

### 4.6 Heatmap (Θερμικός Χάρτης)
```python
import plotly.express as px
import pandas as pd

df = pd.read_excel('Sample-Superstore.xlsx')

# Pivot: Sales by Region & Category
pivot = df.pivot_table(values='Sales', index='Category', columns='Region', aggfunc='sum')

fig = px.imshow(pivot,
                labels=dict(x='Region', y='Category', color='Sales'),
                title='Sales Heatmap: Category x Region',
                text_auto='.2s',  # Show values
                color_continuous_scale='Blues')

fig.show()
```

---

## 5. Προηγμένες Δυνατότητες

### 5.1 Subplots (Πολλαπλά Charts σε Ένα)
```python
from plotly.subplots import make_subplots
import plotly.graph_objects as go
import pandas as pd

df = pd.read_excel('Sample-Superstore.xlsx')

# Create subplots (1 row, 2 columns)
fig = make_subplots(rows=1, cols=2,
                    subplot_titles=('Sales by Category', 'Profit by Category'))

# Subplot 1: Sales
category_sales = df.groupby('Category')['Sales'].sum()
fig.add_trace(go.Bar(x=category_sales.index, y=category_sales.values, name='Sales'),
              row=1, col=1)

# Subplot 2: Profit
category_profit = df.groupby('Category')['Profit'].sum()
fig.add_trace(go.Bar(x=category_profit.index, y=category_profit.values, name='Profit', marker_color='orange'),
              row=1, col=2)

fig.update_layout(title_text='Category Analysis', showlegend=False)
fig.show()
```

---

### 5.2 Animated Charts
```python
import plotly.express as px
import pandas as pd

df = pd.read_excel('Sample-Superstore.xlsx')
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Year'] = df['Order Date'].dt.year

# Yearly sales by Category (animated)
yearly_category = df.groupby(['Year', 'Category'])['Sales'].sum().reset_index()

fig = px.bar(yearly_category,
             x='Category',
             y='Sales',
             color='Category',
             animation_frame='Year',  # Animate by Year
             title='Sales by Category Over Time (2014-2017)',
             range_y=[0, yearly_category['Sales'].max() * 1.1])

fig.show()
```

**Output**: Παίζει animation που δείχνει πώς αλλάζουν οι πωλήσεις ανά χρόνο!

---

### 5.3 Dropdown Menus (Filters)
```python
import plotly.graph_objects as go
import pandas as pd

df = pd.read_excel('Sample-Superstore.xlsx')

# Προετοιμασία δεδομένων για κάθε Category
categories = df['Category'].unique()

# Δημιουργία traces για κάθε category
traces = []
for category in categories:
    category_df = df[df['Category'] == category]
    monthly = category_df.groupby(pd.to_datetime(category_df['Order Date']).dt.to_period('M'))['Sales'].sum()
    traces.append(go.Scatter(x=monthly.index.astype(str), y=monthly.values, name=category, visible=(category == categories[0])))

fig = go.Figure(data=traces)

# Dropdown buttons
buttons = []
for i, category in enumerate(categories):
    visibility = [j == i for j in range(len(categories))]
    buttons.append(dict(label=category, method='update', args=[{'visible': visibility}, {'title': f'Sales Trend: {category}'}]))

fig.update_layout(
    updatemenus=[dict(active=0, buttons=buttons, x=0.17, y=1.15)],
    title='Sales Trend by Category (Select Category)'
)

fig.show()
```

---

### 5.4 Custom Hover Templates
```python
import plotly.express as px
import pandas as pd

df = pd.read_excel('Sample-Superstore.xlsx')

# Scatter with custom hover
fig = px.scatter(df,
                 x='Sales',
                 y='Profit',
                 color='Category',
                 hover_data={'Sales': ':$.2f',  # Format as currency
                             'Profit': ':$.2f',
                             'Category': True})

# Custom hover template
fig.update_traces(
    hovertemplate='<b>%{customdata[2]}</b><br>' +
                  'Sales: %{x:$.2f}<br>' +
                  'Profit: %{y:$.2f}<br>' +
                  '<extra></extra>'  # Remove trace name
)

fig.show()
```

---

## 6. Styling & Themes

### 6.1 Color Palettes
```python
import plotly.express as px
import pandas as pd

df = pd.read_excel('Sample-Superstore.xlsx')
category_sales = df.groupby('Category')['Sales'].sum().reset_index()

# Builtin color palettes
fig = px.bar(category_sales, x='Category', y='Sales',
             color='Category',
             color_discrete_sequence=px.colors.qualitative.Set2)  # Soft colors

fig.show()

# Άλλες palettes: Pastel, Bold, Dark24, Light24, Plotly, D3, G10, T10
```

---

### 6.2 Custom Themes
```python
import plotly.express as px
import pandas as pd

df = pd.read_excel('Sample-Superstore.xlsx')
monthly_sales = df.groupby(pd.to_datetime(df['Order Date']).dt.to_period('M'))['Sales'].sum().reset_index()

fig = px.line(monthly_sales, x='Order Date', y='Sales')

# Dark theme
fig.update_layout(
    template='plotly_dark',  # Themes: plotly, plotly_dark, ggplot2, seaborn, simple_white
    title='Monthly Sales Trend',
    font=dict(family='Arial', size=14, color='white'),
    plot_bgcolor='#1e1e1e',
    paper_bgcolor='#1e1e1e'
)

fig.show()
```

---

### 6.3 Custom Colors & Fonts
```python
import plotly.express as px
import pandas as pd

df = pd.read_excel('Sample-Superstore.xlsx')
category_sales = df.groupby('Category')['Sales'].sum().reset_index()

# Custom brand colors
brand_colors = {
    'Furniture': '#FF6B6B',
    'Office Supplies': '#4ECDC4',
    'Technology': '#45B7D1'
}

fig = px.bar(category_sales, x='Category', y='Sales', color='Category',
             color_discrete_map=brand_colors)

fig.update_layout(
    title={'text': 'Sales by Category', 'font': {'size': 24, 'family': 'Arial Black'}},
    font=dict(family='Arial', size=14),
    showlegend=False
)

fig.show()
```

---

## 7. Exporting Charts

### 7.1 Export to HTML (Interactive)
```python
import plotly.express as px
import pandas as pd

df = pd.read_excel('Sample-Superstore.xlsx')
category_sales = df.groupby('Category')['Sales'].sum().reset_index()

fig = px.bar(category_sales, x='Category', y='Sales', title='Sales by Category')

# Export as HTML (interactive!)
fig.write_html('sales_chart.html')
print("Chart saved as sales_chart.html")
```

**Use case**: Στείλτε το HTML file σε stakeholders που μπορούν να το ανοίξουν στον browser!

---

### 7.2 Export to Static Images (PNG, PDF)
```python
# Requires: uv pip install kaleido

fig.write_image('sales_chart.png', width=1200, height=800)
fig.write_image('sales_chart.pdf')
```

**Use case**: PowerPoint presentations, reports

---

### 7.3 Embed in Presentations
```python
# Export multiple charts for a presentation
import plotly.express as px
import pandas as pd

df = pd.read_excel('Sample-Superstore.xlsx')

# Chart 1: Sales by Category
fig1 = px.bar(df.groupby('Category')['Sales'].sum().reset_index(),
              x='Category', y='Sales', title='Sales by Category')
fig1.write_html('slide1_sales_category.html')

# Chart 2: Monthly Trend
monthly = df.groupby(pd.to_datetime(df['Order Date']).dt.to_period('M'))['Sales'].sum().reset_index()
fig2 = px.line(monthly, x='Order Date', y='Sales', title='Monthly Sales Trend')
fig2.write_html('slide2_monthly_trend.html')

# Chart 3: Regional Performance
fig3 = px.bar(df.groupby('Region')['Sales'].sum().reset_index(),
              x='Region', y='Sales', title='Sales by Region')
fig3.write_html('slide3_regional.html')

print("3 presentation charts exported!")
```

---

## 8. Hands-On Lab: Γραφήματα που Εντυπωσιάζουν

### Lab 1: Executive Dashboard Charts

**Στόχος**: Δημιουργήστε 4 professional charts για executive presentation

```python
import plotly.express as px
import pandas as pd
from plotly.subplots import make_subplots
import plotly.graph_objects as go

# Load data
df = pd.read_excel('Sample-Superstore.xlsx')
df['Order Date'] = pd.to_datetime(df['Order Date'])

# === CHART 1: KPI Overview (Metric Cards) ===
total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()
profit_margin = (total_profit / total_sales) * 100
order_count = len(df)

fig1 = go.Figure()
fig1.add_trace(go.Indicator(
    mode='number+delta',
    value=total_sales,
    title={'text': 'Total Sales'},
    number={'prefix': '$', 'valueformat': ',.0f'},
    delta={'reference': 2000000, 'relative': True}
))
fig1.write_html('chart1_kpi.html')

# === CHART 2: Sales Trend with Forecast ===
monthly_sales = df.groupby(df['Order Date'].dt.to_period('M'))['Sales'].sum().reset_index()
monthly_sales['Order Date'] = monthly_sales['Order Date'].astype(str)

fig2 = px.line(monthly_sales, x='Order Date', y='Sales',
               title='Monthly Sales Trend',
               markers=True)
fig2.update_layout(
    hovermode='x unified',
    yaxis_title='Sales ($)',
    xaxis_title=''
)
fig2.write_html('chart2_trend.html')

# === CHART 3: Category Performance (Stacked Bar) ===
category_region = df.groupby(['Category', 'Region'])['Sales'].sum().reset_index()

fig3 = px.bar(category_region, x='Category', y='Sales', color='Region',
              title='Sales by Category & Region',
              text='Sales',
              barmode='group')
fig3.update_traces(texttemplate='$%{text:.2s}', textposition='outside')
fig3.write_html('chart3_category.html')

# === CHART 4: Top 10 Products (Horizontal Bar) ===
top_products = df.groupby('Product Name')['Profit'].sum().sort_values(ascending=True).tail(10).reset_index()

fig4 = px.bar(top_products, x='Profit', y='Product Name',
              title='Top 10 Products by Profit',
              orientation='h',
              text='Profit')
fig4.update_traces(texttemplate='$%{text:.2s}', textposition='outside')
fig4.update_layout(yaxis={'categoryorder': 'total ascending'})
fig4.write_html('chart4_top_products.html')

print("✅ 4 executive charts created!")
```

---

### Lab 2: Diagnostic Analytics - Εντοπισμός Προβλημάτων

```python
import plotly.express as px
import pandas as pd

df = pd.read_excel('Sample-Superstore.xlsx')

# Προσθήκη Profit Margin
df['Profit Margin'] = (df['Profit'] / df['Sales']) * 100

# === Πρόβλημα: Ποια προϊόντα έχουν αρνητικά κέρδη; ===

# Negative profit products
negative_profit = df[df['Profit'] < 0].groupby('Sub-Category').agg({
    'Profit': 'sum',
    'Sales': 'sum'
}).reset_index()

negative_profit['Loss Amount'] = -negative_profit['Profit']  # Positive για visualization

fig = px.bar(negative_profit.sort_values('Loss Amount', ascending=False),
             x='Sub-Category',
             y='Loss Amount',
             title='Products with Losses (Negative Profit)',
             text='Loss Amount',
             color='Loss Amount',
             color_continuous_scale='Reds')

fig.update_traces(texttemplate='$%{text:,.0f}', textposition='outside')
fig.update_layout(
    xaxis_title='Sub-Category',
    yaxis_title='Loss ($)',
    showlegend=False
)

fig.write_html('diagnostic_losses.html')

# Insight: "Tables" και "Bookcases" χάνουν χρήματα!
print("⚠️ Diagnostic chart created: diagnostic_losses.html")
```

---

### Lab 3: Comparative Analysis (Year-over-Year)

```python
import plotly.express as px
import pandas as pd

df = pd.read_excel('Sample-Superstore.xlsx')
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Year'] = df['Order Date'].dt.year
df['Month'] = df['Order Date'].dt.month

# Monthly sales by Year
monthly_yearly = df.groupby(['Year', 'Month'])['Sales'].sum().reset_index()

fig = px.line(monthly_yearly, x='Month', y='Sales', color='Year',
              title='Year-over-Year Sales Comparison',
              markers=True)

fig.update_layout(
    xaxis=dict(tickmode='linear', tick0=1, dtick=1),
    yaxis_title='Sales ($)',
    xaxis_title='Month',
    hovermode='x unified'
)

fig.write_html('yoy_comparison.html')
print("📊 Year-over-Year comparison created!")
```

---

## 9. Best Practices για Professional Charts

### ✅ DO
1. **Clear titles**: "Monthly Sales Trend (2014-2017)" > "Chart 1"
2. **Axis labels**: Always label axes with units
3. **Color consistency**: Ίδια χρώματα για ίδιες categories σε όλα τα charts
4. **Simplicity**: Μην υπερφορτώνετε με πληροφορίες
5. **Hover data**: Προσθέστε extra context
6. **Responsive design**: Test σε διαφορετικά screen sizes

### ❌ DON'T
1. **3D charts**: Δύσκολα στην ανάγνωση (use 2D)
2. **Too many colors**: Stick to 3-5 colors
3. **Tiny fonts**: Minimum 12px
4. **Pie charts με >6 slices**: Use bar chart instead
5. **Missing legends**: Πάντα legend όταν έχετε multiple series

---

## 10. Comparison: Excel vs Plotly

### Scenario: CEO ζητάει Sales Analysis για Board Meeting

#### Excel Approach (30 minutes)
1. Open Excel file
2. Create pivot table
3. Insert chart
4. Manual formatting
5. Copy-paste to PowerPoint
6. **Result**: Static chart, δεν μπορείς να δεις details χωρίς Excel

#### Plotly Approach (10 minutes)
```python
import plotly.express as px
import pandas as pd

df = pd.read_excel('Sample-Superstore.xlsx')
fig = px.bar(df.groupby('Category')['Sales'].sum().reset_index(),
             x='Category', y='Sales', title='Sales by Category',
             text='Sales')
fig.update_traces(texttemplate='$%{text:.2s}')
fig.write_html('board_meeting_chart.html')
```

**Result**: Interactive HTML chart, CEO μπορεί να κάνει zoom/hover για details!

---

## 11. Troubleshooting

### Issue 1: Chart δεν εμφανίζεται
```python
# Αν δεν βλέπετε το chart στο browser:
fig.show()  # Opens in browser automatically

# Εναλλακτικά:
fig.write_html('chart.html')  # Ανοίξτε το manually
```

### Issue 2: Αργή απόδοση με μεγάλα datasets
```python
# Αν έχετε >100K rows, sample τα δεδομένα:
df_sample = df.sample(10000)  # Random 10K rows
fig = px.scatter(df_sample, x='Sales', y='Profit')
```

### Issue 3: Fonts δεν φαίνονται σωστά
```python
fig.update_layout(font=dict(family='Arial'))  # Safe fallback
```

---

## 12. Πρακτική Εργασία (Assignment)

### Στόχος
Δημιουργήστε ένα **presentation-ready report** με 5 interactive charts που αναλύουν το Sample Superstore dataset.

### Requirements
1. **KPI Summary**: Total Sales, Profit, Orders (use Indicator chart)
2. **Trend Analysis**: Monthly sales trend (line chart)
3. **Category Performance**: Sales by Category & Region (grouped bar chart)
4. **Geographic Analysis**: Sales by State (bubble map - advanced!)
5. **Diagnostic Chart**: Ποια Sub-Categories έχουν χαμηλό profit margin; (bar chart)

### Deliverables
- `charts_report.py` (Python script που δημιουργεί τα 5 charts)
- `charts/` folder με 5 HTML files

### Bonus Points (+10%)
- Custom theme (dark mode ή brand colors)
- Animated chart
- Subplots (2+ charts σε ένα)

---

## Ασκήσεις Αυτο-Αξιολόγησης

### Level 1: Basic
1. Δημιουργήστε bar chart για Sales by Region
2. Δημιουργήστε line chart για Profit trend (monthly)
3. Εξάγετε το chart ως HTML

### Level 2: Intermediate
4. Δημιουργήστε scatter plot: Discount vs Profit Margin (colored by Category)
5. Δημιουργήστε pie chart για Sales distribution by Ship Mode
6. Προσθέστε custom hover template που δείχνει Sales και Profit

### Level 3: Advanced
7. Δημιουργήστε subplots: Sales vs Profit by Category (2 charts δίπλα-δίπλα)
8. Δημιουργήστε animated bar chart που δείχνει Top 10 Customers ανά χρόνο
9. Δημιουργήστε dashboard με dropdown filter για Category selection

---

## Πηγές & Περαιτέρω Μελέτη

### Documentation
- [Plotly Python Documentation](https://plotly.com/python/)
- [Plotly Express API](https://plotly.com/python/plotly-express/)
- [Plotly Graph Objects](https://plotly.com/python/graph-objects/)

### Gallery & Examples
- [Plotly Chart Gallery](https://plotly.com/python/basic-charts/)
- [Plotly Community Forum](https://community.plotly.com/)

### Tutorials
- "Interactive Data Visualization with Plotly" - DataCamp
- "Plotly for Python Tutorial" - Real Python

---

## Προετοιμασία για την Επόμενη Εβδομάδα

### Εβδομάδα 9: Το Πρώτο σας Analytics Dashboard
Θα μάθουμε:
- Streamlit basics
- Συνδυασμός Plotly charts σε web app
- Filters, widgets, layouts

### To-Do
1. Ολοκληρώστε την εργασία της εβδομάδας (5 charts)
2. Εξασκηθείτε με διαφορετικά chart types
3. Εγκαταστήστε Streamlit: `uv pip install streamlit`

---

**Καλή Επιτυχία!** 📊

Για ερωτήσεις: eClass Forum ή hagyropoulos@unipi.gr
