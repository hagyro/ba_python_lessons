"""
Εβδομάδα 12 - Άσκηση 1: Data Exploration με AI
==============================================

Στόχος: Δημιουργήστε μια comprehensive data exploration function με AI assistance

Οδηγίες:
1. Χρησιμοποιήστε το Google Gemini CLI (Ctrl+I / Cmd+I) για να δημιουργήσετε
   την παρακάτω function
2. Συγκρίνετε τον χρόνο που χρειάζεστε με vs χωρίς AI
3. Βελτιώστε την function με επιπλέον features

Dataset: Online Retail Dataset
Columns: InvoiceNo, StockCode, Description, Quantity, InvoiceDate,
         UnitPrice, CustomerID, Country
"""

import pandas as pd
import numpy as np
from datetime import datetime

# TODO: Χρησιμοποιήστε Gemini για να δημιουργήσετε την explore_retail_data function
#
# Prompt Suggestion:
# """
# Create a comprehensive data exploration function for the Online Retail dataset.
#
# The function should:
# 1. Load data from CSV path
# 2. Display basic info (rows, columns, memory usage)
# 3. Show data types and missing values
# 4. Calculate summary statistics
# 5. Identify potential data quality issues:
#    - Negative quantities or prices
#    - Missing customer IDs
#    - Duplicate invoices
# 6. Show top countries and products
# 7. Calculate date range
# 8. Return a structured dictionary with all findings
#
# Include proper error handling and informative print statements.
# """

def explore_retail_data(file_path: str) -> dict:
    """
    Comprehensive data exploration για Online Retail dataset

    Args:
        file_path: Path to CSV file

    Returns:
        Dictionary με exploration results
    """
    # TODO: Implement με AI assistance
    pass


# TODO: Test την function σας
if __name__ == "__main__":
    # Δοκιμάστε με το dataset σας
    # report = explore_retail_data('../../datasets/online_retail.csv')
    # print(report)
    pass


# BONUS Challenge:
# Επεκτείνετε την function για να δημιουργεί:
# 1. Αυτόματα visualizations (histograms, bar charts)
# 2. Correlation analysis
# 3. HTML report export
