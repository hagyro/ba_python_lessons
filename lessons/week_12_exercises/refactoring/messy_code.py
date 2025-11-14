"""
Εβδομάδα 12 - Άσκηση 3: Code Refactoring με AI
==============================================

Στόχος: Μετατρέψτε αυτόν τον "βρώμικο" κώδικα σε production-ready code
        χρησιμοποιώντας AI assistance

Οδηγίες:
1. Αναγνωρίστε τα προβλήματα του κώδικα
2. Χρησιμοποιήστε Gemini για να προτείνει improvements
3. Εφαρμόστε best practices:
   - Proper naming conventions
   - Function decomposition
   - Error handling
   - Type hints
   - Documentation
   - Efficient pandas operations
"""

import pandas as pd

# Prompt για Gemini:
# """
# Αναλύστε τον παρακάτω κώδικα και προτείνετε refactoring με:
# 1. Descriptive variable/function names
# 2. Proper function decomposition (single responsibility)
# 3. Type hints
# 4. Docstrings
# 5. Error handling
# 6. Efficient pandas operations (vectorization instead of loops)
# 7. Constants για magic numbers
# 8. Better code organization
# """

# ΠΡΟΒΛΗΜΑΤΙΚΟΣ ΚΩΔΙΚΑΣ - ΝΑ REFACTOR-ΑΡΕΙ!

def f(x):
    d = pd.read_csv(x)
    d['r'] = d['Quantity'] * d['UnitPrice']
    d = d[d['r'] > 0]
    d['InvoiceDate'] = pd.to_datetime(d['InvoiceDate'])
    d['m'] = d['InvoiceDate'].dt.month
    d['y'] = d['InvoiceDate'].dt.year

    r = {}

    # Αργός loop αντί για pandas aggregation!
    t = 0
    for i in range(len(d)):
        t = t + d.iloc[i]['r']
    r['t'] = t

    # Άλλος αργός loop
    c = {}
    for i in range(len(d)):
        ctry = d.iloc[i]['Country']
        if ctry in c:
            c[ctry] = c[ctry] + d.iloc[i]['r']
        else:
            c[ctry] = d.iloc[i]['r']
    r['c'] = c

    # Magic numbers χωρίς εξήγηση
    d2 = d[d['r'] > 100]
    d3 = d[d['r'] < 1000]

    # Χωρίς error handling
    avg = d['r'].mean()
    r['avg'] = avg

    # Πολύπλοκη λογική χωρίς comments
    x = d.groupby(['Country', 'y', 'm'])['r'].sum()
    r['x'] = x

    return r

# Χωρίς proper main guard
d = 'data.csv'
result = f(d)
print(result)


# ΔΕΥΤΕΡΟΣ ΠΡΟΒΛΗΜΑΤΙΚΟΣ ΚΩΔΙΚΑΣ

def analysis(file):
    df = pd.read_csv(file)

    # Nested loops - πολύ αργό!
    customers = []
    for i in range(len(df)):
        cid = df.iloc[i]['CustomerID']
        if pd.notna(cid):
            found = False
            for c in customers:
                if c['id'] == cid:
                    c['total'] += df.iloc[i]['Quantity'] * df.iloc[i]['UnitPrice']
                    c['count'] += 1
                    found = True
                    break
            if not found:
                customers.append({
                    'id': cid,
                    'total': df.iloc[i]['Quantity'] * df.iloc[i]['UnitPrice'],
                    'count': 1
                })

    # Χωρίς validation
    top = sorted(customers, key=lambda x: x['total'], reverse=True)[:10]

    return top


# ΤΑ ΠΡΟΒΛΗΜΑΤΑ:
# ===============
# 1. Κακά ονόματα μεταβλητών (d, r, x, f, etc.)
# 2. Κανένα type hint
# 3. Κανένα docstring
# 4. Loops αντί για vectorization
# 5. Magic numbers (100, 1000) χωρίς context
# 6. Κανένα error handling
# 7. Nested loops (O(n²) complexity!)
# 8. Χωρίς separation of concerns
# 9. Hardcoded filenames
# 10. Χωρίς unit tests


# TODO: Δημιουργήστε το clean_code.py με refactored version!
# Χρησιμοποιήστε Gemini για να σας βοηθήσει
