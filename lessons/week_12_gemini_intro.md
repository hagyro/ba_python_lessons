# Εβδομάδα 12: Εισαγωγή στο AI-Assisted Coding με Google Gemini CLI

## Περιγραφή Μαθήματος

Η δωδέκατη εβδομάδα εισάγει τους φοιτητές στο "vibe coding" - την τέχνη της συνεργασίας με AI για την επιτάχυνση της ανάπτυξης κώδικα. Οι φοιτητές θα μάθουν να χρησιμοποιούν το Google Gemini CLI μέσα στο VS Code για να βελτιώσουν τη production ικανότητά τους στην Business Analytics.

## Μαθησιακοί Στόχοι

Μετά το μάθημα, οι φοιτητές θα μπορούν να:
- Κατανοούν τη φιλοσοφία του AI-assisted coding
- Εγκαθιστούν και ρυθμίζουν το Google Gemini CLI στο VS Code
- Χρησιμοποιούν το Gemini για βασικές εργασίες data analysis
- Δημιουργούν αποτελεσματικά prompts για code generation
- Αξιολογούν και βελτιώνουν AI-generated κώδικα

## Θεωρητικό Μέρος (45 λεπτά)

### 1. Τι είναι το Vibe Coding;

**Ορισμός**: Η συνεργατική προσέγγιση στην ανάπτυξη κώδικα όπου ο προγραμματιστής "οδηγεί" και το AI βοηθά, επιταχύνοντας την παραγωγή κώδικα χωρίς να θυσιάζεται η ποιότητα.

**Βασικές Αρχές**:
- **Human in the loop**: Εσείς παίρνετε τις αποφάσεις, το AI προτείνει
- **Iterative refinement**: Βελτιώνετε τα prompts για καλύτερα αποτελέσματα
- **Code understanding**: Καταλαβαίνετε τον κώδικα που παράγεται
- **Quality control**: Πάντα επαληθεύετε και δοκιμάζετε

### 2. Γιατί Google Gemini για Business Analytics;

**Πλεονεκτήματα**:
- Εξειδίκευση σε Python data analysis libraries (pandas, plotly, streamlit)
- Κατανόηση business context και analytics workflows
- Δωρεάν API access για φοιτητές
- Άριστη ενσωμάτωση με VS Code
- Multimodal capabilities (κώδικας, εικόνες, δεδομένα)

**Use Cases στην Business Analytics**:
- Γρήγορη data exploration και cleaning
- Δημιουργία visualizations από φυσική γλώσσα
- Debugging και optimization κώδικα
- Documentation και comments
- Refactoring για καλύτερη οργάνωση

### 3. AI-Assisted vs Traditional Coding

| Παραδοσιακός Τρόπος | AI-Assisted Vibe Coding |
|---------------------|-------------------------|
| Google → Stack Overflow → Copy/Paste | Περιγραφή → AI generates → Review |
| 30+ λεπτά για boilerplate code | 2-3 λεπτά με AI assistance |
| Manual documentation | Auto-generated docs |
| Trial & error debugging | AI-suggested fixes |
| Αργή εκμάθηση νέων libraries | Instant examples & explanations |

**Προσοχή**: Το AI δεν αντικαθιστά την κατανόηση - την επιταχύνει!

### 4. Ηθική και Best Practices

**Τι πρέπει να κάνετε**:
- ✅ Καταλαβαίνετε κάθε γραμμή κώδικα που χρησιμοποιείτε
- ✅ Δοκιμάζετε τον AI-generated κώδικα
- ✅ Αναφέρετε τη χρήση AI στην τεκμηρίωση (όπου απαιτείται)
- ✅ Χρησιμοποιείτε AI για μάθηση και productivity

**Τι ΔΕΝ πρέπει να κάνετε**:
- ❌ Copy-paste χωρίς κατανόηση
- ❌ Εκτέλεση κώδικα χωρίς review
- ❌ Εμπιστοσύνη σε AI για critical business logic χωρίς validation
- ❌ Κοινοποίηση sensitive data στο AI

## Πρακτικό Μέρος (2 ώρες)

### Lab Setup (30 λεπτά)

#### Βήμα 1: Εγκατάσταση Google Gemini CLI

```bash
# Εγκατάσταση με pip
pip install google-generativeai

# Ή με uv (recommended)
uv pip install google-generativeai
```

#### Βήμα 2: API Key Setup

1. Επισκεφθείτε: https://makersuite.google.com/app/apikey
2. Δημιουργήστε νέο API key (δωρεάν για φοιτητές)
3. Προσθέστε στο `.env` file:

```bash
# .env (ΠΡΟΣΟΧΗ: ΜΗΝ κάνετε commit αυτό το file!)
GOOGLE_API_KEY=your_api_key_here
```

4. Προσθέστε `.env` στο `.gitignore`:

```bash
echo ".env" >> .gitignore
```

#### Βήμα 3: VS Code Extensions

Εγκαταστήστε:
- **Google Gemini** (επίσημο extension)
- **Continue** (AI coding assistant που υποστηρίζει Gemini)
- **Python** (ήδη εγκατεστημένο)

#### Βήμα 4: Ρύθμιση στο VS Code

1. Πατήστε `Ctrl+Shift+P` (Windows/Linux) ή `Cmd+Shift+P` (Mac)
2. Πληκτρολογήστε: "Continue: Add API Key"
3. Επιλέξτε "Google Gemini"
4. Εισάγετε το API key σας

#### Βήμα 5: Δοκιμή

Ανοίξτε ένα Python file και πατήστε `Ctrl+I` για να ανοίξει το Gemini chat.

### Hands-On Exercise 1: Data Exploration με AI (30 λεπτά)

**Σενάριο**: Έχετε το Online Retail dataset και θέλετε γρήγορη exploratory analysis.

#### Παραδοσιακός τρόπος (10+ λεπτά):
```python
import pandas as pd

# Φόρτωση
df = pd.read_csv('online_retail.csv')

# Manual exploration
print(df.head())
print(df.info())
print(df.describe())
# ... και πολλά άλλα
```

#### Vibe Coding με Gemini (2-3 λεπτά):

**Prompt στο VS Code**:
```
Create a comprehensive data exploration function for the Online Retail dataset.
Include: missing values analysis, data types, statistical summary,
and identify potential data quality issues. Return a structured report.
```

**Αποτέλεσμα** (AI-generated):
```python
import pandas as pd
import numpy as np

def explore_retail_data(file_path):
    """
    Comprehensive data exploration for Online Retail dataset

    Args:
        file_path (str): Path to CSV file

    Returns:
        dict: Structured exploration report
    """
    df = pd.read_csv(file_path)

    report = {
        'basic_info': {
            'rows': len(df),
            'columns': len(df.columns),
            'memory_usage': df.memory_usage(deep=True).sum() / 1024**2  # MB
        },
        'missing_values': {
            col: {
                'count': df[col].isna().sum(),
                'percentage': (df[col].isna().sum() / len(df)) * 100
            }
            for col in df.columns if df[col].isna().any()
        },
        'data_types': df.dtypes.to_dict(),
        'numerical_summary': df.describe().to_dict(),
        'quality_issues': []
    }

    # Identify quality issues
    if 'Quantity' in df.columns and (df['Quantity'] < 0).any():
        report['quality_issues'].append('Negative quantities detected')

    if 'UnitPrice' in df.columns and (df['UnitPrice'] < 0).any():
        report['quality_issues'].append('Negative prices detected')

    # Duplicates
    duplicates = df.duplicated().sum()
    if duplicates > 0:
        report['quality_issues'].append(f'{duplicates} duplicate rows found')

    return report

# Usage
report = explore_retail_data('online_retail.csv')
print(f"Dataset: {report['basic_info']['rows']} rows, {report['basic_info']['columns']} columns")
print(f"Missing values: {len(report['missing_values'])} columns affected")
print(f"Data quality issues: {', '.join(report['quality_issues'])}")
```

**Εργασία**:
1. Εκτελέστε τον AI-generated κώδικα
2. Επαληθεύστε τα αποτελέσματα manually
3. Προσθέστε 2 ακόμα quality checks (π.χ. outliers, invalid dates)

### Hands-On Exercise 2: Visualization με Φυσική Γλώσσα (30 λεπτά)

**Στόχος**: Δημιουργία interactive chart με ένα prompt.

**Prompt**:
```
Create an interactive Plotly chart showing monthly sales trends
for the Online Retail dataset. Include:
- Total revenue per month
- Number of orders per month
- Average order value
Use a professional color scheme and add hover tooltips.
```

**Αναμενόμενο αποτέλεσμα**: Πλήρης Python κώδικας με plotly που:
- Επεξεργάζεται τα δεδομένα
- Δημιουργεί το chart
- Έχει proper labels και formatting

**Challenge**: Βελτιώστε το prompt για να περιλαμβάνει:
- Filtering κατά χώρα
- Comparison με previous year
- Seasonal patterns highlighting

### Hands-On Exercise 3: Code Refactoring (30 λεπτά)

**Σενάριο**: Έχετε "βρώμικο" κώδικα από το Week 9 που χρειάζεται refactoring.

**Βρώμικος Κώδικας**:
```python
# Bad code - πολύ μακρύς, χωρίς functions, hard to read
import pandas as pd
import plotly.express as px

df = pd.read_csv('data.csv')
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
df['Revenue'] = df['Quantity'] * df['UnitPrice']
df = df[df['Quantity'] > 0]
df = df[df['UnitPrice'] > 0]
monthly = df.groupby(pd.Grouper(key='InvoiceDate', freq='M'))['Revenue'].sum().reset_index()
fig = px.line(monthly, x='InvoiceDate', y='Revenue')
fig.show()
```

**Prompt για Gemini**:
```
Refactor this code following best practices:
1. Create modular functions
2. Add type hints
3. Add comprehensive docstrings
4. Add error handling
5. Make it reusable for different datasets

[paste the bad code]
```

**Εργασία**:
1. Συγκρίνετε το before/after
2. Δοκιμάστε το refactored code
3. Εξηγήστε τι βελτιώθηκε και γιατί

## Ασκήσεις για το Σπίτι

### Άσκηση 1: Smart Data Cleaning
Χρησιμοποιήστε Gemini για να δημιουργήσετε μια comprehensive data cleaning pipeline για το Online Retail dataset που:
- Χειρίζεται missing values
- Αφαιρεί outliers
- Διορθώνει data types
- Δημιουργεί νέες features (π.χ. day of week, hour)

### Άσκηση 2: Documentation Generator
Πάρτε τον κώδικα από το Week 10 dashboard και χρησιμοποιήστε Gemini για να:
- Προσθέσετε docstrings σε όλες τις functions
- Δημιουργήσετε README.md με usage examples
- Προσθέσετε inline comments για πολύπλοκα τμήματα

### Άσκηση 3: Prompt Engineering Practice
Δημιουργήστε 5 διαφορετικά prompts για την ίδια εργασία (π.χ. "create a bar chart") και συγκρίνετε:
- Ποιότητα κώδικα
- Completeness
- Performance
- Readability

Τεκμηριώστε τι κάνει ένα prompt αποτελεσματικό.

## Πόροι

### Επίσημη Τεκμηρίωση
- Google Gemini API: https://ai.google.dev/docs
- Gemini for VS Code: https://marketplace.visualstudio.com/items?itemName=google.gemini

### Tutorials
- Prompt Engineering Guide: https://www.promptingguide.ai/
- AI-Assisted Coding Best Practices: https://github.blog/ai-assisted-coding/

### Εργαλεία
- Continue.dev: https://continue.dev/docs
- Google AI Studio: https://makersuite.google.com/

## Αξιολόγηση Εβδομάδας

**Quiz (10 λεπτά)**:
1. Ποιες είναι οι 3 βασικές αρχές του vibe coding;
2. Πότε ΔΕΝ πρέπει να χρησιμοποιείτε AI-generated κώδικα;
3. Γράψτε ένα prompt για να δημιουργήσετε KPI dashboard

**Πρακτική Αξιολόγηση**:
Χρησιμοποιήστε Gemini για να δημιουργήσετε μια data analysis function και εξηγήστε:
- Το prompt που χρησιμοποιήσατε
- Τι αλλάξατε στον AI-generated κώδικα
- Γιατί αυτές οι αλλαγές ήταν απαραίτητες

## Tips για Επιτυχία

1. **Start Small**: Ξεκινήστε με απλά prompts και βελτιώστε σταδιακά
2. **Be Specific**: Όσο πιο συγκεκριμένο το prompt, τόσο καλύτερο το αποτέλεσμα
3. **Iterate**: Μη περιμένετε τέλειο κώδικα με το πρώτο prompt
4. **Verify Always**: Πάντα ελέγχετε τον AI-generated κώδικα
5. **Learn from AI**: Χρησιμοποιήστε τα AI examples για να μάθετε νέα patterns

## Επόμενη Εβδομάδα

**Εβδομάδα 13**: Προηγμένες τεχνικές vibe coding - Multi-step workflows, debugging με AI, optimization, και ενσωμάτωση στο analytics pipeline.

---

**Σημείωση**: Όλα τα API keys πρέπει να παραμείνουν ιδιωτικά. Μην τα κάνετε commit στο Git!
