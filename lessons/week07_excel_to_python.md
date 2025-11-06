# Εβδομάδα 7: Από το Excel στο Python

## Μαθησιακοί Στόχοι
Μετά το τέλος αυτού του μαθήματος, θα μπορείτε να:
- Εγκαταστήσετε Python, VS Code και τα απαραίτητα libraries
- Φορτώνετε και επεξεργάζεστε datasets με Pandas
- Εκτελείτε βασικές αναλύσεις δεδομένων (filtering, grouping, aggregations)
- Μετατρέπετε Excel workflows σε Python code
- Κατανοείτε πότε να χρησιμοποιείτε Python αντί για Excel

---

## 1. Γιατί Python αντί για Excel;

### Excel: Πλεονεκτήματα
- Εύκολο, οικείο interface
- Drag-and-drop operations
- Άμεση visualizations
- Καλό για μικρά datasets (<100K rows)

### Python: Πλεονεκτήματα
- **Automation**: Ένα script τρέχει σε 1000 files
- **Scalability**: Millions of rows χωρίς πρόβλημα
- **Reproducibility**: Shareability, version control (Git)
- **Advanced Analytics**: Machine Learning, APIs, web scraping
- **Custom Dashboards**: Interactive web apps (Streamlit)

### Πότε να χρησιμοποιείτε Python;
| Κριτήριο | Excel | Python |
|---|---|---|
| Dataset size | < 100K rows | > 100K rows |
| Επανάληψη task | Μία φορά | Καθημερινά/Εβδομαδιαίως |
| Automation | Όχι | Ναι |
| Sharing με teammates | PDF/Excel file | Script + Dashboard |
| Advanced analytics | Περιορισμένα | Unlimited |

**Παράδειγμα**: Αν κάνετε την ίδια ανάλυση πωλήσεων κάθε Δευτέρα στο Excel, πιθανώς χάνετε 2-3 ώρες/εβδομάδα που θα μπορούσαν να γίνουν 2 λεπτά με Python script!

---

## 2. Εγκατάσταση Εργαλείων

### 2.1 Python Installation
**Βήμα 1**: Κατέβασμα Python 3.11+
- Πηγαίνετε στο https://www.python.org/downloads/
- Κατεβάστε την τελευταία έκδοση (3.11 ή νεότερη)
- **Windows**: Κατά την εγκατάσταση, τσεκάρετε "Add Python to PATH"
- **Mac/Linux**: Python συνήθως είναι προεγκατεστημένο

**Βήμα 2**: Επαλήθευση
Ανοίξτε Terminal (Mac/Linux) ή Command Prompt (Windows):
```bash
python --version
# Θα πρέπει να δείτε: Python 3.11.x ή νεότερο
```

### 2.2 VS Code Installation
**Visual Studio Code** = Το καλύτερο δωρεάν IDE για Python

**Βήμα 1**: Download
- https://code.visualstudio.com
- Εγκαταστήστε για το OS σας

**Βήμα 2**: Extensions
Ανοίξτε VS Code → Extensions (Ctrl+Shift+X) → Εγκαταστήστε:
1. **Python** (by Microsoft)
2. **Jupyter** (by Microsoft)
3. **Pylance** (by Microsoft)

### 2.3 Package Manager: uv
Το **uv** είναι ένα γρήγορο Python package manager (πολύ πιο γρήγορο από pip)

**Installation**:
```bash
# Mac/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**Επαλήθευση**:
```bash
uv --version
```

### 2.4 Python Libraries Installation
Θα χρησιμοποιήσουμε τα παρακάτω libraries:
- **pandas**: Data manipulation (το "Excel" της Python)
- **numpy**: Numerical computations
- **plotly**: Interactive charts
- **streamlit**: Web dashboards

**Installation με uv**:
```bash
# Δημιουργία φακέλου project
mkdir ba_analytics
cd ba_analytics

# Εγκατάσταση libraries
uv pip install pandas numpy plotly streamlit openpyxl
```

---

## 3. Πρώτα Βήματα με Python & Pandas

### 3.1 Δημιουργία Πρώτου Script

**Βήμα 1**: Ανοίξτε VS Code → File → New File → Αποθηκεύστε ως `analysis.py`

**Βήμα 2**: Γράψτε τον πρώτο κώδικα:
```python
# analysis.py
import pandas as pd

# Φόρτωση δεδομένων
df = pd.read_excel('Sample-Superstore.xlsx')

# Εμφάνιση πρώτων 5 γραμμών
print(df.head())

# Βασικές πληροφορίες
print(df.info())
```

**Βήμα 3**: Τρέξτε το script
```bash
python analysis.py
```

### 3.2 Κατανόηση του Pandas DataFrame

Ένα **DataFrame** είναι το Python equivalent ενός Excel spreadsheet:
- **Rows** = Παρατηρήσεις (π.χ. παραγγελίες)
- **Columns** = Μεταβλητές (π.χ. Sales, Profit, Category)

**Βασικές Εντολές**:
```python
import pandas as pd

# Φόρτωση δεδομένων
df = pd.read_excel('Sample-Superstore.xlsx')

# Πόσες γραμμές και στήλες;
print(df.shape)  # (9994, 21) = 9994 rows, 21 columns

# Ονόματα στηλών
print(df.columns)

# Πρώτες 10 γραμμές
print(df.head(10))

# Τελευταίες 5 γραμμές
print(df.tail())

# Στατιστικά summary
print(df.describe())
```

---

## 4. Από Excel σε Python: Παραλληλισμοί

### 4.1 Filtering (Φιλτράρισμα)

**Excel**: Click στο column header → Filter → Select values

**Python**:
```python
# Παραγγελίες από California
california_orders = df[df['State'] == 'California']

# Πωλήσεις > $1000
high_sales = df[df['Sales'] > 1000]

# Κατηγορία Technology ΚΑΙ Profit > 100
tech_profit = df[(df['Category'] == 'Technology') & (df['Profit'] > 100)]

# Πολλαπλά states
states = ['California', 'Texas', 'New York']
multi_states = df[df['State'].isin(states)]
```

### 4.2 Sorting (Ταξινόμηση)

**Excel**: Select column → Data → Sort

**Python**:
```python
# Ταξινόμηση κατά Sales (descending)
df_sorted = df.sort_values('Sales', ascending=False)

# Ταξινόμηση κατά πολλαπλές στήλες
df_sorted = df.sort_values(['Category', 'Sales'], ascending=[True, False])
```

### 4.3 Aggregations (Συγκεντρωτικά)

**Excel**: SUMIF, AVERAGEIF, COUNTIF, Pivot Tables

**Python**:
```python
# Total Sales
total_sales = df['Sales'].sum()

# Average Profit
avg_profit = df['Profit'].mean()

# Count παραγγελιών
order_count = df.shape[0]  # ή df['Order ID'].count()

# Min/Max
max_sale = df['Sales'].max()
min_profit = df['Profit'].min()
```

### 4.4 Group By (Pivot Tables)

**Excel**: Insert → Pivot Table

**Python**:
```python
# Sales ανά Category
category_sales = df.groupby('Category')['Sales'].sum()
print(category_sales)

# Πολλαπλές aggregations
summary = df.groupby('Category').agg({
    'Sales': ['sum', 'mean', 'count'],
    'Profit': ['sum', 'mean']
})
print(summary)

# Group by πολλαπλές στήλες
region_category = df.groupby(['Region', 'Category'])['Sales'].sum()
print(region_category)
```

### 4.5 Δημιουργία Νέων Στηλών (Calculated Fields)

**Excel**: Νέα στήλη → Τύπος (π.χ. `=B2/C2`)

**Python**:
```python
# Profit Margin = Profit / Sales
df['Profit Margin'] = df['Profit'] / df['Sales']

# Discount Category
df['Discount Level'] = df['Discount'].apply(lambda x:
    'High' if x > 0.2 else 'Medium' if x > 0.1 else 'Low'
)

# Συνένωση στηλών
df['Full Name'] = df['First Name'] + ' ' + df['Last Name']
```

---

## 5. Hands-On Lab: Ανάλυση Sample Superstore με Python

### Άσκηση 1: Βασική Εξερεύνηση
```python
import pandas as pd

# Φόρτωση δεδομένων
df = pd.read_excel('Sample-Superstore.xlsx')

# 1. Πόσες παραγγελίες έχουμε;
print(f"Total Orders: {len(df)}")

# 2. Ποιες κατηγορίες υπάρχουν;
print(df['Category'].unique())

# 3. Ποια είναι η μέση τιμή παραγγελίας;
print(f"Average Sales: ${df['Sales'].mean():.2f}")

# 4. Ποιο είναι το συνολικό κέρδος;
print(f"Total Profit: ${df['Profit'].sum():.2f}")
```

**Αναμενόμενο Output**:
```
Total Orders: 9994
Categories: ['Furniture' 'Office Supplies' 'Technology']
Average Sales: $229.86
Total Profit: $286,397.02
```

---

### Άσκηση 2: Top 10 Products
```python
# Top 10 προϊόντα με τα υψηλότερα κέρδη
top_products = (df.groupby('Product Name')['Profit']
                .sum()
                .sort_values(ascending=False)
                .head(10))

print(top_products)

# Αποθήκευση σε Excel
top_products.to_excel('top_10_products.xlsx')
```

---

### Άσκηση 3: Sales by Category & Region
```python
# Pivot table: Sales ανά Category και Region
pivot = df.pivot_table(
    values='Sales',
    index='Category',
    columns='Region',
    aggfunc='sum'
)

print(pivot)

# Format ως currency
pivot_formatted = pivot.applymap(lambda x: f"${x:,.2f}")
print(pivot_formatted)
```

**Αναμενόμενο Output**:
```
Region          Central       East      South       West
Category
Furniture    $211,526.16  $295,283.70  $287,890.98  $353,509.07
Office...    $377,847.69  $460,432.84  $390,591.79  $516,914.44
Technology   $269,575.17  $461,109.93  $263,932.64  $460,485.37
```

---

### Άσκηση 4: Filtering & Analysis
```python
# Βρείτε όλες τις παραγγελίες που:
# - Έγιναν το 2017
# - Είναι από την κατηγορία Technology
# - Έχουν Profit > $100

# Πρώτα μετατρέπουμε το Order Date σε datetime
df['Order Date'] = pd.to_datetime(df['Order Date'])

# Filtering
filtered = df[
    (df['Order Date'].dt.year == 2017) &
    (df['Category'] == 'Technology') &
    (df['Profit'] > 100)
]

print(f"Found {len(filtered)} orders")
print(f"Total Sales: ${filtered['Sales'].sum():.2f}")
print(f"Total Profit: ${filtered['Profit'].sum():.2f}")

# Αποθήκευση results
filtered.to_excel('2017_tech_profitable.xlsx', index=False)
```

---

### Άσκηση 5: Automated Excel Report
```python
import pandas as pd

# Φόρτωση δεδομένων
df = pd.read_excel('Sample-Superstore.xlsx')

# Δημιουργία Excel file με πολλαπλά sheets
with pd.ExcelWriter('sales_report.xlsx', engine='openpyxl') as writer:

    # Sheet 1: Raw data
    df.to_excel(writer, sheet_name='Raw Data', index=False)

    # Sheet 2: Sales by Category
    category_summary = df.groupby('Category').agg({
        'Sales': 'sum',
        'Profit': 'sum',
        'Order ID': 'count'
    }).rename(columns={'Order ID': 'Order Count'})
    category_summary.to_excel(writer, sheet_name='Category Summary')

    # Sheet 3: Monthly Sales
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    df['Year-Month'] = df['Order Date'].dt.to_period('M')
    monthly = df.groupby('Year-Month')['Sales'].sum()
    monthly.to_excel(writer, sheet_name='Monthly Sales')

    # Sheet 4: Top 20 Customers
    top_customers = df.groupby('Customer Name')['Sales'].sum().sort_values(ascending=False).head(20)
    top_customers.to_excel(writer, sheet_name='Top Customers')

print("Report generated: sales_report.xlsx")
```

---

## 6. Data Cleaning (Καθαρισμός Δεδομένων)

### 6.1 Missing Values
```python
# Έλεγχος για missing values
print(df.isnull().sum())

# Διαγραφή γραμμών με missing values
df_clean = df.dropna()

# Αντικατάσταση missing values
df['Profit'].fillna(0, inplace=True)  # Replace NaN με 0
df['Category'].fillna('Unknown', inplace=True)  # Replace με 'Unknown'
```

### 6.2 Duplicates
```python
# Έλεγχος για duplicates
print(f"Duplicates: {df.duplicated().sum()}")

# Διαγραφή duplicates
df_unique = df.drop_duplicates()

# Διαγραφή duplicates βάσει συγκεκριμένων στηλών
df_unique = df.drop_duplicates(subset=['Order ID'])
```

### 6.3 Data Type Conversion
```python
# Μετατροπή σε datetime
df['Order Date'] = pd.to_datetime(df['Order Date'])

# Μετατροπή σε numeric
df['Sales'] = pd.to_numeric(df['Sales'], errors='coerce')  # Invalid → NaN

# Μετατροπή σε category (για memory efficiency)
df['Category'] = df['Category'].astype('category')
```

---

## 7. Comparison: Excel vs Python Performance

### Test: Grouping 100,000 rows
| Task | Excel | Python (Pandas) |
|---|---|---|
| Load data | 5 seconds | 0.5 seconds |
| Group by + Sum | 30 seconds | 0.1 seconds |
| Export results | 10 seconds | 0.3 seconds |
| **Total** | **45 seconds** | **0.9 seconds** |

**Python is 50x faster!**

---

## 8. Best Practices

### 8.1 Code Organization
```python
# BAD: Όλα σε ένα script χωρίς comments
import pandas as pd
df=pd.read_excel('data.xlsx')
result=df.groupby('Category')['Sales'].sum()
print(result)

# GOOD: Organized με comments
import pandas as pd

# Load data
df = pd.read_excel('Sample-Superstore.xlsx')

# Data cleaning
df = df.dropna()

# Analysis: Total sales by category
category_sales = df.groupby('Category')['Sales'].sum()

# Display results
print(category_sales)
```

### 8.2 Variable Naming
```python
# BAD
df1 = pd.read_excel('data.xlsx')
x = df1.groupby('Category')['Sales'].sum()

# GOOD
sales_data = pd.read_excel('Sample-Superstore.xlsx')
category_sales = sales_data.groupby('Category')['Sales'].sum()
```

### 8.3 Reusable Functions
```python
def load_and_clean_data(file_path):
    """Load Excel file and perform basic cleaning"""
    df = pd.read_excel(file_path)
    df = df.dropna()
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    return df

def calculate_category_metrics(df):
    """Calculate sales and profit by category"""
    return df.groupby('Category').agg({
        'Sales': 'sum',
        'Profit': 'sum'
    })

# Usage
df = load_and_clean_data('Sample-Superstore.xlsx')
metrics = calculate_category_metrics(df)
print(metrics)
```

---

## 9. Common Errors & Troubleshooting

### Error 1: ModuleNotFoundError
```
ModuleNotFoundError: No module named 'pandas'
```
**Solution**:
```bash
uv pip install pandas
```

### Error 2: File not found
```
FileNotFoundError: [Errno 2] No such file or directory: 'data.xlsx'
```
**Solution**: Βεβαιωθείτε ότι το file είναι στον ίδιο φάκελο με το script, ή δώστε το full path:
```python
df = pd.read_excel('C:/Users/YourName/Documents/data.xlsx')
```

### Error 3: KeyError
```
KeyError: 'Salez'
```
**Solution**: Typo στο column name. Τσεκάρετε:
```python
print(df.columns)  # Δείτε τα σωστά ονόματα
```

---

## 10. Πρακτική Εργασία (Assignment)

### Στόχος
Δημιουργήστε ένα Python script που αναλύει το Sample Superstore dataset και παράγει automated Excel report.

### Requirements
1. Φορτώστε το `Sample-Superstore.xlsx`
2. Κάντε τους εξής υπολογισμούς:
   - Total Sales, Total Profit, Order Count
   - Sales by Category
   - Sales by Region
   - Top 10 Customers (by total sales)
   - Bottom 10 Products (by profit)
   - Monthly sales trend (2014-2017)
3. Εξαγάγετε όλα τα results σε ένα Excel file με πολλαπλά sheets

### Starter Code
```python
import pandas as pd

# Load data
df = pd.read_excel('Sample-Superstore.xlsx')

# TODO: Implement the analysis

# Export to Excel
with pd.ExcelWriter('my_analysis.xlsx') as writer:
    # TODO: Write different sheets
    pass

print("Analysis complete!")
```

### Παραδοτέα
- `analysis.py` (το Python script)
- `my_analysis.xlsx` (το output)

---

## Ασκήσεις Αυτο-Αξιολόγησης

### Level 1: Basic
1. Φορτώστε το Sample Superstore και εμφανίστε τις πρώτες 10 γραμμές
2. Πόσες unique κατηγορίες προϊόντων υπάρχουν;
3. Ποια είναι η μέση τιμή παραγγελίας (Sales);

### Level 2: Intermediate
4. Βρείτε τα top 5 states με τις περισσότερες πωλήσεις
5. Υπολογίστε το profit margin (Profit/Sales) για κάθε παραγγελία
6. Δημιουργήστε pivot table: Sales ανά Year και Category

### Level 3: Advanced
7. Ποια υποκατηγορία (Sub-Category) έχει αρνητικά κέρδη;
8. Δημιουργήστε νέα στήλη "Ship Duration" (Ship Date - Order Date)
9. Βρείτε ποιοι πελάτες έχουν κάνει παραγγελίες και στις 4 regions

---

## Πηγές & Περαιτέρω Μελέτη

### Documentation
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Python for Data Analysis - Wes McKinney](https://wesmckinney.com/book/)

### Tutorials
- [Pandas Cheat Sheet](https://pandas.pydata.org/Pandas_Cheat_Sheet.pdf)
- [Real Python - Pandas Tutorials](https://realpython.com/learning-paths/pandas-data-science/)

### Videos
- "Python for Data Analysis" - Corey Schafer (YouTube)
- "Pandas Tutorial" - Data School (YouTube)

---

## Προετοιμασία για την Επόμενη Εβδομάδα

### Εβδομάδα 8: Διαδραστικά Γραφήματα
Θα μάθουμε:
- Plotly library για interactive charts
- Hover effects, zoom, filters
- Εξαγωγή charts ως HTML

### To-Do
1. Ολοκληρώστε την εργασία της εβδομάδας
2. Εξασκηθείτε με τις ασκήσεις αυτο-αξιολόγησης
3. Εγκαταστήστε Plotly: `uv pip install plotly`

---

**Καλή Επιτυχία!** 🐍

Για ερωτήσεις: eClass Forum ή hagyropoulos@unipi.gr
