"""
Εβδομάδα 13 - Lab Exercise 2: AI-Assisted Debugging Workshop
===========================================================

ΠΡΟΒΛΗΜΑ 1: Performance Optimization
====================================

Αυτός ο κώδικας είναι ΠΟΛΥ ΑΡΓΟΣ! ⏱️

Στόχος: Χρησιμοποιήστε Gemini για να βρείτε και να διορθώσετε
        τα performance bottlenecks

Οδηγίες:
1. Τρέξτε τον κώδικα και μετρήστε το execution time
2. Χρησιμοποιήστε Gemini με prompt:
   "Analyze this code και identify performance bottlenecks. Suggest optimizations."
3. Εφαρμόστε τις προτάσεις
4. Συγκρίνετε το νέο execution time
"""

import pandas as pd
import numpy as np
import time


def calculate_customer_metrics_slow(df: pd.DataFrame) -> pd.DataFrame:
    """
    ΠΡΟΒΛΗΜΑ: Αυτή η function είναι ΠΟΛΥ αργή για μεγάλα datasets!

    Βρείτε γιατί και διορθώστε το με AI assistance
    """
    print("⏱️  Starting slow calculation...")
    start_time = time.time()

    results = []

    # BOTTLENECK 1: Iterating over rows αντί για vectorization
    for index, row in df.iterrows():
        customer_id = row['CustomerID']

        if pd.notna(customer_id):
            # BOTTLENECK 2: Filtering inside loop
            customer_data = df[df['CustomerID'] == customer_id]

            # BOTTLENECK 3: Multiple aggregations separately
            total_spend = 0
            for _, cust_row in customer_data.iterrows():
                total_spend += cust_row['Quantity'] * cust_row['UnitPrice']

            transaction_count = 0
            for _, cust_row in customer_data.iterrows():
                transaction_count += 1

            last_purchase = customer_data['InvoiceDate'].max()

            results.append({
                'CustomerID': customer_id,
                'TotalSpend': total_spend,
                'TransactionCount': transaction_count,
                'LastPurchase': last_purchase
            })

    result_df = pd.DataFrame(results)

    # BOTTLENECK 4: Removing duplicates at the end
    result_df = result_df.drop_duplicates(subset=['CustomerID'])

    elapsed_time = time.time() - start_time
    print(f"⚠️  Slow version took: {elapsed_time:.2f} seconds")

    return result_df


# TODO: Create optimized version με AI assistance
# Prompt:
# """
# Optimize the calculate_customer_metrics_slow function using pandas vectorization.
#
# Requirements:
# - Use groupby instead of loops
# - Calculate all metrics in one aggregation
# - Remove duplicates before processing
# - Target: 50-100x faster!
#
# Return the same structure but με efficient pandas operations.
# """

def calculate_customer_metrics_fast(df: pd.DataFrame) -> pd.DataFrame:
    """
    OPTIMIZED VERSION - TODO: Implement με AI assistance
    """
    print("⚡ Starting fast calculation...")
    start_time = time.time()

    # TODO: Your optimized code here

    elapsed_time = time.time() - start_time
    print(f"✅ Fast version took: {elapsed_time:.2f} seconds")

    pass


# ΠΡΟΒΛΗΜΑ 2: Memory Leak
# =======================

def analyze_monthly_trends_memory_leak(df: pd.DataFrame, months: int = 12) -> dict:
    """
    ΠΡΟΒΛΗΜΑ: Αυτή η function τρώει ΠΟΛΥ ΜΝΗΜΗ!

    Χρησιμοποιήστε Gemini για να βρείτε το memory leak
    """
    results = {}

    for month in range(1, months + 1):
        # MEMORY LEAK: Storing entire DataFrames in dict
        monthly_data = df[df['InvoiceDate'].dt.month == month].copy()
        results[f'month_{month}'] = monthly_data  # Όλο το DataFrame!

        # MEMORY LEAK: Creating unnecessary copies
        for i in range(100):
            temp_df = monthly_data.copy()  # Γιατί;;;
            _ = temp_df['Revenue'].sum()

    return results


# TODO: Create memory-efficient version
# Prompt:
# """
# Fix the memory leak in analyze_monthly_trends_memory_leak.
#
# Issues to fix:
# - Don't store entire DataFrames in dict, only aggregated metrics
# - Remove unnecessary DataFrame copies
# - Use efficient aggregation
#
# The function should return dict με monthly metrics (revenue, transactions, etc.)
# όχι entire DataFrames!
# """

def analyze_monthly_trends_efficient(df: pd.DataFrame, months: int = 12) -> dict:
    """
    MEMORY-EFFICIENT VERSION - TODO: Implement
    """
    # TODO: Your efficient code here
    pass


# ΠΡΟΒΛΗΜΑ 3: Caching Issue
# =========================

# PROBLEM: No caching για expensive operations!
def load_and_process_data(file_path: str) -> pd.DataFrame:
    """
    ΠΡΟΒΛΗΜΑ: Φορτώνει τα data από το αρχείο ΚΑΘΕ ΦΟΡΑ!

    Αν χρησιμοποιείται σε Streamlit, θα είναι ΠΑΡΑ ΠΟΛΥ αργό
    """
    print(f"📁 Loading data from {file_path}...")  # Θα το δείτε πολλές φορές!

    df = pd.read_csv(file_path, encoding='latin-1')
    df['Revenue'] = df['Quantity'] * df['UnitPrice']
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

    # Expensive calculation χωρίς cache
    df['RollingAvg'] = df.groupby('CustomerID')['Revenue'].transform(
        lambda x: x.rolling(window=3, min_periods=1).mean()
    )

    return df


# TODO: Add proper caching
# Prompt για Streamlit apps:
# """
# Add @st.cache_data decorator στη load_and_process_data function για να
# cache το result. Include proper error handling και TTL configuration.
# """

# TODO: Για non-Streamlit apps, use functools.lru_cache


def test_performance():
    """
    Test function για σύγκριση performance
    """
    print("=" * 60)
    print("PERFORMANCE TESTING")
    print("=" * 60)
    print()

    # Create sample data
    print("Creating sample data...")
    n_rows = 10000  # Αρχίστε με λίγα rows για testing
    sample_df = pd.DataFrame({
        'CustomerID': np.random.choice(range(1000), n_rows),
        'Quantity': np.random.randint(1, 100, n_rows),
        'UnitPrice': np.random.uniform(1, 100, n_rows),
        'InvoiceDate': pd.date_range('2010-01-01', periods=n_rows, freq='H')
    })

    print(f"✓ Created {len(sample_df):,} sample rows\n")

    # Test slow version
    print("Testing SLOW version...")
    slow_result = calculate_customer_metrics_slow(sample_df.head(1000))  # Test με 1000 rows
    print()

    # Test fast version (TODO: uncomment όταν το υλοποιήσετε)
    # print("Testing FAST version...")
    # fast_result = calculate_customer_metrics_fast(sample_df)
    # print()

    # Compare results
    # print("Comparing results...")
    # TODO: Verify ότι τα αποτελέσματα είναι τα ίδια


if __name__ == "__main__":
    test_performance()


# OPTIMIZATION TARGETS:
# ====================
# □ 50-100x faster execution με vectorization
# □ 10x less memory usage με proper aggregation
# □ Instant load times με caching
# □ Same results, dramatically better performance
#
# Χρησιμοποιήστε Gemini για να πετύχετε αυτούς τους στόχους!
