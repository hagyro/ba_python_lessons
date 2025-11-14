# Datasets για BA Python Lessons

## Online Retail Dataset

Το κύριο dataset που χρησιμοποιείται στο μάθημα είναι το **Online Retail Dataset** από το UCI Machine Learning Repository.

### Περιγραφή

Αυτό το dataset περιέχει όλες τις transactions που έγιναν μεταξύ 01/12/2010 και 09/12/2011 για ένα UK-based online retail e-commerce.

**Στατιστικά**:
- 541,909 transactions
- 4,372 unique customers
- 4,070 unique products
- 38 countries
- Χρονική περίοδος: 12 μήνες (Dec 2010 - Dec 2011)

### Columns

| Column | Type | Description |
|--------|------|-------------|
| InvoiceNo | string | Μοναδικός αριθμός τιμολογίου (6-digit). Αν ξεκινάει με 'C', είναι cancellation/return |
| StockCode | string | Κωδικός προϊόντος (5-digit) |
| Description | string | Όνομα προϊόντος |
| Quantity | integer | Ποσότητα προϊόντος ανά transaction. Αρνητικές τιμές = returns |
| InvoiceDate | datetime | Ημερομηνία και ώρα transaction |
| UnitPrice | float | Τιμή ανά μονάδα σε GBP (£) |
| CustomerID | float | Μοναδικός αριθμός customer (5-digit). **Προσοχή**: Μερικά transactions δεν έχουν CustomerID (guest checkouts) |
| Country | string | Χώρα όπου ο customer κατοικεί |

### Download Instructions

#### Επιλογή 1: UCI Repository (Recommended)

```bash
# Download απευθείας από UCI
wget https://archive.ics.uci.edu/ml/machine-learning-databases/00352/Online%20Retail.xlsx

# Ή με curl
curl -O https://archive.ics.uci.edu/ml/machine-learning-databases/00352/Online%20Retail.xlsx
```

Μετά convert το Excel σε CSV:

```python
import pandas as pd

# Read Excel file
df = pd.read_excel('Online Retail.xlsx')

# Save as CSV
df.to_csv('online_retail.csv', index=False)
```

#### Επιλογή 2: Kaggle

Το dataset διατίθεται και στο Kaggle:
https://www.kaggle.com/datasets/mashlyn/online-retail-ii-uci

```bash
# Install Kaggle CLI
pip install kaggle

# Download (requires Kaggle API token)
kaggle datasets download -d mashlyn/online-retail-ii-uci

# Unzip
unzip online-retail-ii-uci.zip
```

#### Επιλογή 3: Python Download Script

Χρησιμοποιήστε το παρακάτω script:

```python
"""
Download Online Retail Dataset
"""
import pandas as pd
import urllib.request
from pathlib import Path

def download_online_retail(output_path='online_retail.csv'):
    """
    Download και save το Online Retail dataset
    """
    print("📥 Downloading Online Retail dataset...")

    url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/00352/Online%20Retail.xlsx'

    try:
        # Download
        temp_file = 'temp_online_retail.xlsx'
        urllib.request.urlretrieve(url, temp_file)
        print("✓ Downloaded Excel file")

        # Convert to CSV
        print("📊 Converting to CSV...")
        df = pd.read_excel(temp_file)
        df.to_csv(output_path, index=False)
        print(f"✓ Saved as {output_path}")

        # Clean up
        Path(temp_file).unlink()

        # Show info
        print(f"\n📈 Dataset Info:")
        print(f"  Rows: {len(df):,}")
        print(f"  Columns: {len(df.columns)}")
        print(f"  Date Range: {df['InvoiceDate'].min()} to {df['InvoiceDate'].max()}")
        print(f"  File Size: {Path(output_path).stat().st_size / 1024**2:.2f} MB")

        return df

    except Exception as e:
        print(f"❌ Error: {e}")
        return None

if __name__ == "__main__":
    download_online_retail('online_retail.csv')
```

### Data Cleaning Recommendations

Το dataset έχει μερικά data quality issues που πρέπει να χειριστείτε:

#### 1. Missing CustomerIDs

```python
# Check missing CustomerIDs
missing_pct = df['CustomerID'].isnull().sum() / len(df) * 100
print(f"Missing CustomerIDs: {missing_pct:.1f}%")  # ~25%

# Επιλογές:
# - Remove για customer-focused analysis
# - Keep για overall sales analysis
df_with_customers = df[df['CustomerID'].notna()]
```

#### 2. Negative Quantities (Returns)

```python
# Check returns
returns = (df['Quantity'] < 0).sum()
print(f"Returns: {returns:,}")  # ~10,000 rows

# Remove returns αν δεν τα αναλύετε
df_clean = df[df['Quantity'] > 0]

# Ή analyze returns separately
df_returns = df[df['Quantity'] < 0]
```

#### 3. Zero/Negative Prices

```python
# Remove invalid prices
df_clean = df[(df['UnitPrice'] > 0)]
```

#### 4. Cancelled Transactions

```python
# Remove cancellations (InvoiceNo starts με 'C')
df_clean = df[~df['InvoiceNo'].str.startswith('C', na=False)]
```

#### 5. Missing Descriptions

```python
# Check missing
print(f"Missing Descriptions: {df['Description'].isnull().sum()}")

# Remove ή fill
df_clean = df[df['Description'].notna()]
```

### Complete Cleaning Pipeline

```python
def clean_online_retail(df: pd.DataFrame) -> pd.DataFrame:
    """
    Comprehensive cleaning για Online Retail dataset
    """
    print(f"Original rows: {len(df):,}")

    # 1. Remove cancellations
    df = df[~df['InvoiceNo'].str.startswith('C', na=False)]
    print(f"After removing cancellations: {len(df):,}")

    # 2. Remove returns
    df = df[df['Quantity'] > 0]
    print(f"After removing returns: {len(df):,}")

    # 3. Remove invalid prices
    df = df[df['UnitPrice'] > 0]
    print(f"After removing invalid prices: {len(df):,}")

    # 4. Remove missing descriptions
    df = df[df['Description'].notna()]
    print(f"After removing missing descriptions: {len(df):,}")

    # 5. Calculate Revenue
    df['Revenue'] = df['Quantity'] * df['UnitPrice']

    # 6. Parse dates
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

    # 7. Add time features
    df['Year'] = df['InvoiceDate'].dt.year
    df['Month'] = df['InvoiceDate'].dt.month
    df['DayOfWeek'] = df['InvoiceDate'].dt.day_name()
    df['Hour'] = df['InvoiceDate'].dt.hour

    print(f"\n✅ Final clean dataset: {len(df):,} rows")

    return df


# Usage
df = pd.read_csv('online_retail.csv')
df_clean = clean_online_retail(df)
df_clean.to_csv('online_retail_clean.csv', index=False)
```

### Sample Data για Testing

Αν θέλετε να δοκιμάσετε code χωρίς το full dataset:

```python
# Create sample (10,000 rows)
df_sample = df.sample(n=10000, random_state=42)
df_sample.to_csv('online_retail_sample.csv', index=False)
```

### Exploratory Analysis Script

```python
"""
Quick exploratory analysis
"""
import pandas as pd

df = pd.read_csv('online_retail.csv', encoding='latin-1')
df['Revenue'] = df['Quantity'] * df['UnitPrice']

print("=" * 60)
print("ONLINE RETAIL DATASET - QUICK STATS")
print("=" * 60)
print()

# Basic info
print(f"📊 Shape: {df.shape}")
print(f"📅 Date Range: {df['InvoiceDate'].min()} to {df['InvoiceDate'].max()}")
print()

# Revenue
print(f"💰 Total Revenue: £{df[df['Revenue']>0]['Revenue'].sum():,.2f}")
print(f"💸 Average Transaction: £{df[df['Revenue']>0]['Revenue'].mean():.2f}")
print()

# Customers
print(f"👥 Unique Customers: {df['CustomerID'].nunique():,}")
print(f"🛒 Total Transactions: {df['InvoiceNo'].nunique():,}")
print()

# Products
print(f"📦 Unique Products: {df['StockCode'].nunique():,}")
print(f"🌍 Countries: {df['Country'].nunique()}")
print()

# Top countries
print("🌍 Top 5 Countries:")
top_countries = df.groupby('Country')['Revenue'].sum().nlargest(5)
for country, revenue in top_countries.items():
    print(f"  {country}: £{revenue:,.2f}")
print()

# Data quality
print("⚠️  Data Quality Issues:")
print(f"  Missing CustomerID: {df['CustomerID'].isnull().sum():,} ({df['CustomerID'].isnull().sum()/len(df)*100:.1f}%)")
print(f"  Negative Quantities: {(df['Quantity']<0).sum():,}")
print(f"  Zero Prices: {(df['UnitPrice']==0).sum():,}")
print(f"  Missing Descriptions: {df['Description'].isnull().sum():,}")
```

---

## Alternative Datasets

Αν θέλετε να δοκιμάσετε και άλλα datasets:

### 1. Superstore Sales

- **Source**: Tableau Sample Data
- **Size**: ~10K rows
- **Use Case**: Retail analytics, regional analysis
- **Download**: Included με Tableau Public

### 2. E-commerce Data

- **Source**: Kaggle
- **Link**: https://www.kaggle.com/datasets/carrie1/ecommerce-data
- **Size**: 100K+ rows
- **Use Case**: Customer behavior, product recommendations

### 3. Instacart Market Basket

- **Source**: Kaggle
- **Link**: https://www.kaggle.com/c/instacart-market-basket-analysis
- **Size**: 3M+ rows
- **Use Case**: Market basket analysis, recommendations

---

## Help & Troubleshooting

### Issue: File Too Large

```python
# Read σε chunks
chunk_size = 50000
chunks = pd.read_csv('online_retail.csv', chunksize=chunk_size)

# Process each chunk
for chunk in chunks:
    # Your processing here
    pass
```

### Issue: Memory Error

```python
# Optimize data types
df['InvoiceNo'] = df['InvoiceNo'].astype('category')
df['StockCode'] = df['StockCode'].astype('category')
df['Country'] = df['Country'].astype('category')

# Use float32 instead of float64
df['UnitPrice'] = df['UnitPrice'].astype('float32')
```

### Issue: Encoding Errors

```python
# Try different encodings
df = pd.read_csv('online_retail.csv', encoding='latin-1')
# Or
df = pd.read_csv('online_retail.csv', encoding='iso-8859-1')
```

---

## License και Citation

**Dataset License**: Public Domain (UCI ML Repository)

**Citation**:
```
Daqing Chen, Sai Liang Sain, and Kun Guo.
Online Retail II UCI Machine Learning Repository.
University of California, Irvine, School of Information and Computer Sciences.
https://archive.ics.uci.edu/ml/datasets/Online+Retail+II
```

---

**Questions?** Ask on eClass forum!
