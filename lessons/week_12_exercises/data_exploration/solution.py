"""
Εβδομάδα 12 - Άσκηση 1: Data Exploration με AI - ΛΥΣΗ
=====================================================

Αυτή είναι μια παράδειγμα λύση που δημιουργήθηκε με AI assistance.
Η δική σας λύση μπορεί να είναι διαφορετική και εξίσου έγκυρη!
"""

import pandas as pd
import numpy as np
from datetime import datetime
from typing import Dict, Any


def explore_retail_data(file_path: str) -> Dict[str, Any]:
    """
    Comprehensive data exploration για Online Retail dataset

    Args:
        file_path: Path to CSV file

    Returns:
        Dictionary με exploration results
    """
    try:
        # Load data
        print(f"📊 Loading data from {file_path}...")
        df = pd.read_csv(file_path, encoding='latin-1')

        # Basic info
        basic_info = {
            'rows': len(df),
            'columns': len(df.columns),
            'memory_mb': df.memory_usage(deep=True).sum() / 1024**2,
            'column_names': df.columns.tolist()
        }

        print(f"✓ Loaded {basic_info['rows']:,} rows, {basic_info['columns']} columns")
        print(f"  Memory usage: {basic_info['memory_mb']:.2f} MB\n")

        # Data types and missing values
        data_quality = {
            'dtypes': df.dtypes.to_dict(),
            'missing_values': df.isnull().sum().to_dict(),
            'missing_percent': (df.isnull().sum() / len(df) * 100).to_dict()
        }

        print("📋 Missing Values:")
        for col, count in data_quality['missing_values'].items():
            if count > 0:
                pct = data_quality['missing_percent'][col]
                print(f"  {col}: {count:,} ({pct:.1f}%)")
        print()

        # Data quality issues
        issues = {}

        # Negative quantities
        if 'Quantity' in df.columns:
            neg_qty = (df['Quantity'] < 0).sum()
            issues['negative_quantities'] = int(neg_qty)
            if neg_qty > 0:
                print(f"⚠️  {neg_qty:,} negative quantities found (returns?)")

        # Negative prices
        if 'UnitPrice' in df.columns:
            neg_price = (df['UnitPrice'] < 0).sum()
            issues['negative_prices'] = int(neg_price)
            if neg_price > 0:
                print(f"⚠️  {neg_price:,} negative prices found")

        # Missing CustomerID
        if 'CustomerID' in df.columns:
            missing_cust = df['CustomerID'].isnull().sum()
            issues['missing_customer_id'] = int(missing_cust)
            print(f"⚠️  {missing_cust:,} transactions without CustomerID")

        # Duplicate invoices
        if 'InvoiceNo' in df.columns:
            dup_invoices = df['InvoiceNo'].duplicated().sum()
            issues['duplicate_invoices'] = int(dup_invoices)
            print(f"ℹ️  {dup_invoices:,} duplicate invoice entries (line items)")

        print()

        # Summary statistics for numeric columns
        numeric_summary = df.describe().to_dict()

        # Top countries
        if 'Country' in df.columns:
            top_countries = df['Country'].value_counts().head(10).to_dict()
            print("🌍 Top 10 Countries:")
            for country, count in list(top_countries.items())[:5]:
                print(f"  {country}: {count:,}")
            print(f"  ... and {len(top_countries)-5} more\n")
        else:
            top_countries = {}

        # Top products
        if 'Description' in df.columns:
            top_products = df['Description'].value_counts().head(10).to_dict()
            print("📦 Top 10 Products:")
            for product, count in list(top_products.items())[:5]:
                product_short = product[:50] + '...' if len(str(product)) > 50 else product
                print(f"  {product_short}: {count:,}")
            print(f"  ... and {len(top_products)-5} more\n")
        else:
            top_products = {}

        # Date range
        date_info = {}
        if 'InvoiceDate' in df.columns:
            df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
            date_info = {
                'start_date': df['InvoiceDate'].min(),
                'end_date': df['InvoiceDate'].max(),
                'date_range_days': (df['InvoiceDate'].max() - df['InvoiceDate'].min()).days
            }
            print(f"📅 Date Range:")
            print(f"  From: {date_info['start_date']}")
            print(f"  To: {date_info['end_date']}")
            print(f"  Duration: {date_info['date_range_days']} days\n")

        # Revenue calculation (if possible)
        revenue_info = {}
        if 'Quantity' in df.columns and 'UnitPrice' in df.columns:
            df['Revenue'] = df['Quantity'] * df['UnitPrice']
            revenue_info = {
                'total_revenue': float(df['Revenue'].sum()),
                'avg_transaction': float(df['Revenue'].mean()),
                'max_transaction': float(df['Revenue'].max()),
                'min_transaction': float(df['Revenue'].min())
            }
            print(f"💰 Revenue Statistics:")
            print(f"  Total: £{revenue_info['total_revenue']:,.2f}")
            print(f"  Average: £{revenue_info['avg_transaction']:,.2f}")
            print(f"  Max: £{revenue_info['max_transaction']:,.2f}\n")

        print("✅ Exploration completed!\n")

        # Return comprehensive report
        return {
            'basic_info': basic_info,
            'data_quality': data_quality,
            'issues': issues,
            'numeric_summary': numeric_summary,
            'top_countries': top_countries,
            'top_products': top_products,
            'date_info': date_info,
            'revenue_info': revenue_info,
            'timestamp': datetime.now().isoformat()
        }

    except FileNotFoundError:
        print(f"❌ Error: File not found: {file_path}")
        return {}
    except Exception as e:
        print(f"❌ Error during exploration: {str(e)}")
        return {}


if __name__ == "__main__":
    # Example usage
    print("=" * 60)
    print("🔍 ONLINE RETAIL DATA EXPLORATION")
    print("=" * 60)
    print()

    # Test με sample data (θα δείτε error αν δεν έχετε το dataset)
    report = explore_retail_data('../../datasets/online_retail.csv')

    # Αποθήκευση report σε file (optional)
    if report:
        import json
        with open('exploration_report.json', 'w') as f:
            # Convert dates to strings for JSON serialization
            report_copy = report.copy()
            if 'date_info' in report_copy:
                for key in report_copy['date_info']:
                    if isinstance(report_copy['date_info'][key], pd.Timestamp):
                        report_copy['date_info'][key] = str(report_copy['date_info'][key])
            json.dump(report_copy, f, indent=2, default=str)
            print("📄 Report saved to exploration_report.json")
