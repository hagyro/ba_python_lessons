"""
Εβδομάδα 13 - Debugging Workshop: Buggy Code
============================================

ΠΡΟΒΛΗΜΑ: Data Quality Issues και Logic Bugs
============================================

Αυτός ο κώδικας έχει BUGS! 🐛

Στόχος: Χρησιμοποιήστε Gemini για να βρείτε και να διορθώσετε όλα τα bugs

Οδηγίες:
1. Διαβάστε τον κώδικα και προσπαθήστε να εντοπίσετε bugs
2. Τρέξτε τον κώδικα και δείτε τα errors
3. Χρησιμοποιήστε Gemini με prompts όπως:
   "Debug this code και explain τα προβλήματα"
   "This function returns wrong results, γιατί;"
4. Διορθώστε τα bugs
5. Γράψτε tests για να verify τη λύση
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta


# BUG 1: Division by Zero
# =======================
def calculate_average_order_value(df: pd.DataFrame) -> float:
    """
    Υπολογίζει average order value

    BUG: Τι γίνεται αν δεν υπάρχουν orders;
    """
    total_revenue = df['Revenue'].sum()
    unique_orders = df['InvoiceNo'].nunique()

    # BUG: Δεν ελέγχει για zero division!
    aov = total_revenue / unique_orders

    return aov


# BUG 2: Type Confusion
# =====================
def get_top_customers(df: pd.DataFrame, n: int = 10):
    """
    Επιστρέφει top N customers

    BUG: Return type και data type issues
    """
    # Calculate total spend per customer
    customer_totals = df.groupby('CustomerID')['Revenue'].sum()

    # BUG: Sorting με λάθος direction
    top_customers = customer_totals.sort_values(ascending=True).head(n)

    # BUG: Επιστρέφει Series αντί για dict/list
    # Αυτό μπορεί να προκαλέσει προβλήματα downstream
    return top_customers


# BUG 3: Logic Error
# ==================
def calculate_customer_retention_rate(df: pd.DataFrame) -> float:
    """
    Υπολογίζει customer retention rate

    BUG: Η λογική είναι ΛΑΘΟΣ!
    """
    # Group by customer και month
    df['YearMonth'] = df['InvoiceDate'].dt.to_period('M')

    customer_months = df.groupby(['CustomerID', 'YearMonth']).size().reset_index()

    # BUG: Αυτό δεν υπολογίζει retention σωστά!
    total_customers = customer_months['CustomerID'].nunique()
    total_months = customer_months['YearMonth'].nunique()

    # Εντελώς λάθος formula!
    retention_rate = (total_customers / total_months) * 100

    return retention_rate


# BUG 4: Data Filtering Issue
# ===========================
def get_high_value_transactions(df: pd.DataFrame, threshold: float = 100.0) -> pd.DataFrame:
    """
    Επιστρέφει transactions πάνω από threshold

    BUG: Filtering logic είναι λάθος
    """
    # BUG: Αυτό φιλτράρει ΛΑΘΟΣ!
    # Θέλουμε Revenue > threshold, όχι UnitPrice
    high_value = df[df['UnitPrice'] > threshold]

    # BUG: Δεν αφαιρεί returns (negative quantities)
    # BUG: Δεν ελέγχει για null values

    return high_value


# BUG 5: Date Handling Issues
# ===========================
def calculate_days_since_last_purchase(df: pd.DataFrame) -> pd.Series:
    """
    Υπολογίζει days since last purchase για κάθε customer

    BUG: Multiple date handling issues!
    """
    # BUG: Χρησιμοποιεί hardcoded date αντί για df.max()
    reference_date = datetime(2011, 12, 31)

    # Group by customer
    last_purchase = df.groupby('CustomerID')['InvoiceDate'].max()

    # BUG: Αφαιρεί dates με λάθος τρόπο
    # Datetime - Datetime = Timedelta, όχι days directly
    days_since = reference_date - last_purchase

    # BUG: Επιστρέφει Timedelta objects αντί για integers
    return days_since


# BUG 6: Missing Data Handling
# ============================
def calculate_country_revenue(df: pd.DataFrame) -> dict:
    """
    Υπολογίζει revenue per country

    BUG: Δεν χειρίζεται missing values σωστά
    """
    # BUG: Groupby χωρίς να αφαιρέσει NaN values
    country_revenue = df.groupby('Country')['Revenue'].sum()

    # BUG: Converts to dict με NaN keys
    result = country_revenue.to_dict()

    return result


# BUG 7: String Comparison Issue
# ==============================
def find_specific_product(df: pd.DataFrame, product_name: str) -> pd.DataFrame:
    """
    Βρίσκει συγκεκριμένο προϊόν

    BUG: String matching είναι πολύ strict
    """
    # BUG: Case-sensitive exact match μόνο
    # Δεν θα βρει "white chair" αν ψάξετε για "White Chair"
    matching_products = df[df['Description'] == product_name]

    # BUG: Δεν χειρίζεται null descriptions
    # BUG: Δεν επιστρέφει meaningful message αν δεν βρεθεί τίποτα

    return matching_products


# BUG 8: Aggregation Error
# ========================
def create_monthly_summary(df: pd.DataFrame) -> pd.DataFrame:
    """
    Δημιουργεί monthly summary statistics

    BUG: Aggregation με λάθος results
    """
    df['YearMonth'] = df['InvoiceDate'].dt.to_period('M')

    # BUG: Αυτό δεν κάνει τα aggregations σωστά!
    monthly_summary = df.groupby('YearMonth').agg({
        'Revenue': 'sum',
        'InvoiceNo': 'count',  # BUG: Πρέπει να είναι nunique!
        'CustomerID': 'sum',    # BUG: Sum?? Πρέπει να είναι nunique!
        'Quantity': 'mean'      # BUG: Mean χωρίς context?
    })

    return monthly_summary


# BUG 9: Data Type Issue
# ======================
def calculate_revenue_growth(df: pd.DataFrame) -> float:
    """
    Υπολογίζει revenue growth percentage

    BUG: Data type και calculation issues
    """
    df['YearMonth'] = df['InvoiceDate'].dt.to_period('M')
    monthly_revenue = df.groupby('YearMonth')['Revenue'].sum()

    # BUG: Δεν ελέγχει αν υπάρχουν αρκετά months
    first_month = monthly_revenue.iloc[0]
    last_month = monthly_revenue.iloc[-1]

    # BUG: Integer division issue (Python 2 style)
    growth = (last_month - first_month) / first_month * 100

    # BUG: Επιστρέφει Period object ή weird type
    return growth


# BUG 10: Index Issues
# ====================
def merge_customer_data(transactions_df: pd.DataFrame, customers_df: pd.DataFrame) -> pd.DataFrame:
    """
    Merge transaction και customer data

    BUG: Index και merge issues
    """
    # BUG: Merge χωρίς να specify join type
    # Defaults σε inner join, χάνει data!
    merged = pd.merge(transactions_df, customers_df)

    # BUG: Duplicate column names μετά το merge
    # BUG: Index reset issues

    return merged


# ==================================
# TESTING SECTION
# ==================================

def test_buggy_code():
    """
    Test function που αποκαλύπτει τα bugs
    """
    print("=" * 60)
    print("🐛 TESTING BUGGY CODE")
    print("=" * 60)
    print()

    # Create sample data
    sample_df = pd.DataFrame({
        'InvoiceNo': ['A001', 'A001', 'A002', 'A003'],
        'CustomerID': [1, 1, 2, None],  # Note: NaN customer
        'Description': ['White Chair', 'white chair', 'TABLE', None],  # Case variations, null
        'Quantity': [2, -1, 3, 1],  # Note: Negative (return)
        'UnitPrice': [50.0, 50.0, 200.0, 30.0],
        'InvoiceDate': pd.to_datetime(['2011-01-01', '2011-01-15', '2011-02-01', '2011-03-01']),
        'Country': ['UK', 'UK', None, 'France']  # Note: NaN country
    })
    sample_df['Revenue'] = sample_df['Quantity'] * sample_df['UnitPrice']

    print("Sample data created\n")

    # Test each buggy function
    try:
        print("1. Testing calculate_average_order_value...")
        # Test με empty DataFrame - θα crash!
        empty_df = sample_df.head(0)
        aov = calculate_average_order_value(empty_df)
        print(f"   AOV: {aov}")
    except Exception as e:
        print(f"   ❌ ERROR: {e}\n")

    try:
        print("2. Testing get_top_customers...")
        top = get_top_customers(sample_df, n=2)
        print(f"   Top customers: {top}")
        print(f"   Type: {type(top)}")  # Series ή dict?
    except Exception as e:
        print(f"   ❌ ERROR: {e}\n")

    try:
        print("3. Testing calculate_customer_retention_rate...")
        retention = calculate_customer_retention_rate(sample_df)
        print(f"   Retention rate: {retention:.2f}%")
        print(f"   (Αυτό το νούμερο είναι ΛΑΘΟΣ!)")
    except Exception as e:
        print(f"   ❌ ERROR: {e}\n")

    # TODO: Add more tests για τις άλλες functions

    print("\n" + "=" * 60)
    print("🎯 YOUR TASK: Διορθώστε όλα τα bugs με AI assistance!")
    print("=" * 60)


if __name__ == "__main__":
    test_buggy_code()


# TODO: Create fixed_code.py με τις διορθωμένες versions
#
# Prompts για Gemini:
# ===================
# 1. "Review αυτόν τον κώδικα για bugs. List όλα τα προβλήματα."
# 2. "Fix the division by zero bug in calculate_average_order_value"
# 3. "Correct the retention rate calculation logic"
# 4. "Handle missing values properly in all functions"
# 5. "Add proper error handling και validation"
# 6. "Write unit tests για να verify τις fixes"
