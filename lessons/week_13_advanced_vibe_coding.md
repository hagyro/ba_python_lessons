# Εβδομάδα 13: Προηγμένες Τεχνικές Vibe Coding και Ενσωμάτωση στο Analytics Workflow

## Περιγραφή Μαθήματος

Η τελική εβδομάδα του μαθήματος εστιάζει σε προηγμένες τεχνικές AI-assisted coding για Business Analytics. Οι φοιτητές θα μάθουν να χρησιμοποιούν το Google Gemini για πολύπλοκα workflows, debugging, optimization, και θα ενσωματώσουν το AI στην καθημερινή τους analytics practice.

## Μαθησιακοί Στόχοι

Μετά το μάθημα, οι φοιτητές θα μπορούν να:
- Σχεδιάζουν multi-step AI-assisted workflows
- Χρησιμοποιούν Gemini για debugging και performance optimization
- Δημιουργούν custom AI prompts για domain-specific analytics
- Ενσωματώνουν AI στο end-to-end analytics pipeline
- Αξιολογούν κριτικά τα όρια και τις δυνατότητες του AI coding

## Θεωρητικό Μέρος (45 λεπτά)

### 1. Advanced Prompt Engineering για Analytics

#### Anatomy of a Perfect Analytics Prompt

**Βασικά Στοιχεία**:
1. **Context**: Τι προσπαθείτε να επιτύχετε
2. **Data Description**: Τι δεδομένα έχετε
3. **Requirements**: Τι χρειάζεστε ακριβώς
4. **Constraints**: Τεχνικοί περιορισμοί
5. **Output Format**: Πώς θέλετε το αποτέλεσμα

**Παράδειγμα Αδύναμου Prompt**:
```
Create a sales dashboard
```

**Παράδειγμα Ισχυρού Prompt**:
```
Context: I'm analyzing online retail sales data for a UK e-commerce company.

Data: CSV with columns: InvoiceNo, StockCode, Description, Quantity,
InvoiceDate, UnitPrice, CustomerID, Country. 541K rows covering 2010-2011.

Requirements:
- Create a Streamlit dashboard with 3 pages: Overview, Product Analysis, Customer Insights
- Use Plotly for interactive visualizations
- Include filters for date range and country
- Calculate KPIs: Total Revenue, Average Order Value, Customer Retention Rate
- Show monthly trends and year-over-year comparisons

Constraints:
- Must handle missing CustomerID values gracefully
- Performance: Load time < 3 seconds for initial view
- Mobile-responsive layout

Output:
- Complete Python code with comments
- Separate functions for each page
- Include error handling
- Add caching for data loading
```

#### Prompt Patterns για Analytics

**Pattern 1: Chain of Thought**
```
Step-by-step, create a customer segmentation analysis:
1. First, load the data and show basic statistics
2. Then, calculate RFM scores (Recency, Frequency, Monetary)
3. Next, perform K-means clustering
4. Finally, visualize the segments with interpretable names
```

**Pattern 2: Few-Shot Learning**
```
I want to create KPI cards like these examples:

Example 1: Total Revenue - Display large number with currency, green trend arrow if up
Example 2: Active Customers - Show count with percentage change from last period

Create similar KPI cards for: Average Order Value, Conversion Rate, Churn Rate
```

**Pattern 3: Persona-Based**
```
Act as a senior data analyst at Amazon. Create a product recommendation system
that considers purchase history, browsing behavior, and seasonal trends.
Use industry best practices for collaborative filtering.
```

### 2. Multi-Step AI Workflows

#### Workflow 1: End-to-End Dashboard Creation

```
Step 1 - Data Understanding:
Prompt: "Analyze this dataset structure and suggest appropriate KPIs
for an e-commerce executive dashboard"

Step 2 - Data Preparation:
Prompt: "Create a data cleaning pipeline that handles [specific issues found]"

Step 3 - Visualization Design:
Prompt: "Design a 3-page dashboard layout following executive dashboard
best practices. Include specific chart types for each KPI"

Step 4 - Implementation:
Prompt: "Implement page 1 (Overview) with the agreed design"

Step 5 - Optimization:
Prompt: "Optimize this code for performance. Current load time is 8 seconds,
target is < 3 seconds"
```

#### Workflow 2: Debugging Complex Issues

```
Step 1 - Error Description:
Prompt: "I'm getting this error [paste error]. Here's the relevant code [paste code].
What's causing this?"

Step 2 - Root Cause Analysis:
Prompt: "Explain why this happens and what are the potential edge cases"

Step 3 - Solution:
Prompt: "Provide 3 alternative solutions with pros/cons for each"

Step 4 - Prevention:
Prompt: "Add error handling and validation to prevent this in the future"
```

### 3. AI-Assisted Performance Optimization

**Common Analytics Performance Issues**:
- Slow data loading
- Inefficient pandas operations
- Memory leaks in dashboards
- Unoptimized visualizations

**How AI Can Help**:
1. **Code Profiling**: AI suggests where to profile
2. **Optimization Suggestions**: Alternative approaches (vectorization, caching)
3. **Memory Management**: Identify memory-intensive operations
4. **Refactoring**: More efficient patterns

**Example Optimization Prompt**:
```
This Streamlit dashboard is slow. Profile and optimize:

[paste code]

Focus on:
1. Data loading (currently 5 seconds)
2. Chart rendering (laggy on interaction)
3. Memory usage (crashes with 100K+ rows)

Suggest specific optimizations with before/after comparisons.
```

### 4. Domain-Specific AI Assistants

#### Creating Custom Analytics Agents

**Concept**: "Train" Gemini to be your personal analytics assistant by providing context.

**Template**:
```
You are an expert Business Analytics consultant specializing in e-commerce.

Your expertise includes:
- Retail KPIs and metrics
- Customer behavior analysis
- Sales forecasting
- Inventory optimization

When I ask for help, always:
1. Ask clarifying questions if needed
2. Suggest the most appropriate analysis method
3. Provide Python code using pandas, plotly, streamlit
4. Explain business implications of findings

My current project: [describe your project]

Ready to assist?
```

## Πρακτικό Μέρος (2 ώρες)

### Lab Exercise 1: Complete Dashboard με AI Workflow (45 λεπτά)

**Στόχος**: Δημιουργήστε ένα production-ready analytics dashboard χρησιμοποιώντας AI σε κάθε βήμα.

#### Phase 1: Planning (10 λεπτά)

**Prompt 1 - Requirements Analysis**:
```
I need to create an executive dashboard for online retail sales.

Dataset: 541K transactions, 2010-2011, UK e-commerce
Target users: C-level executives, 5-minute attention span
Goal: Monthly business review and decision support

Suggest:
1. Essential KPIs to track
2. Dashboard structure (pages/sections)
3. Key visualizations
4. Interactive filters needed

Provide a structured plan.
```

**Εργασία**: Αναλύστε την πρόταση του AI και προσαρμόστε την.

#### Phase 2: Data Pipeline (15 λεπτά)

**Prompt 2 - Data Preparation**:
```
Create a comprehensive data preparation module for this dashboard:

Requirements:
- Load CSV efficiently (541K rows)
- Clean data: handle nulls, negatives, outliers
- Create derived features: Month, Year, Revenue, DayOfWeek
- Add caching with st.cache_data
- Return clean DataFrame ready for analysis

Include error handling and logging.
```

**Εργασία**:
1. Εκτελέστε τον κώδικα
2. Δοκιμάστε με το dataset
3. Προσθέστε unit tests

#### Phase 3: Visualization (15 λεπτά)

**Prompt 3 - Interactive Charts**:
```
Create 4 interactive Plotly charts for the Overview page:

1. Monthly Revenue Trend (line chart)
   - Show YoY comparison
   - Add trend line
   - Highlight peak months

2. Top 10 Products (bar chart)
   - Horizontal bars
   - Show revenue and quantity sold
   - Color by profitability

3. Geographic Sales (choropleth map)
   - Revenue by country
   - Interactive tooltips
   - Color scale: light to dark

4. Daily Sales Pattern (heatmap)
   - Day of week vs Hour of day
   - Show transaction count
   - Identify peak times

Use consistent color scheme (professional blue/green).
All charts must have proper titles, labels, and legends.
```

**Εργασία**: Review και customize τα charts.

#### Phase 4: Integration (5 λεπτά)

**Prompt 4 - Streamlit App**:
```
Combine everything into a Streamlit multi-page app:

Structure:
- app.py (main entry point)
- pages/1_Overview.py
- pages/2_Products.py
- pages/3_Customers.py
- utils/data_loader.py
- utils/visualizations.py

Include:
- Sidebar with filters (date range, country)
- Page navigation
- Responsive layout
- Loading spinners
- Error handling

Provide complete file structure and code for all files.
```

### Lab Exercise 2: AI-Assisted Debugging Workshop (30 λεπτά)

**Σενάριο**: Έχετε κώδικα με bugs που πρέπει να διορθώσετε χρησιμοποιώντας Gemini.

#### Bug 1: Performance Issue

**Problematic Code**:
```python
import streamlit as st
import pandas as pd

# This is SLOW!
def calculate_customer_metrics(df):
    results = []
    for customer_id in df['CustomerID'].unique():
        customer_data = df[df['CustomerID'] == customer_id]
        total_spent = (customer_data['Quantity'] * customer_data['UnitPrice']).sum()
        num_orders = customer_data['InvoiceNo'].nunique()
        results.append({
            'CustomerID': customer_id,
            'TotalSpent': total_spent,
            'NumOrders': num_orders
        })
    return pd.DataFrame(results)
```

**Prompt για Gemini**:
```
This function is slow with large datasets. Optimize it using pandas vectorization.
Explain the changes and show performance improvement.
```

**Εργασία**:
1. Πάρτε το optimized code
2. Benchmark before/after με timeit
3. Εξηγήστε γιατί είναι ταχύτερο

#### Bug 2: Memory Leak

**Problematic Code**:
```python
import streamlit as st
import plotly.express as px

# Memory leak - recreates large objects every rerun
df = pd.read_csv('large_file.csv')  # No caching!

for i in range(10):
    fig = px.scatter(df, x='A', y='B')
    st.plotly_chart(fig)  # Creates new chart object every time
```

**Prompt**:
```
Identify and fix memory leaks in this Streamlit code.
Add proper caching and resource management.
```

#### Bug 3: Data Quality Issue

**Problematic Code**:
```python
# Crashes with certain data
revenue = df['Quantity'] * df['UnitPrice']
monthly_revenue = revenue.groupby(df['InvoiceDate'].dt.month).sum()
```

**Prompt**:
```
This code crashes with error: "can only use .dt accessor with datetimelike values"
Fix it and add validation for:
- Invalid dates
- Negative quantities
- Missing values
- Non-numeric prices
```

### Lab Exercise 3: Custom Analytics Agent (30 λεपτά)

**Στόχος**: Δημιουργήστε ένα προσαρμοσμένο AI assistant για το project σας.

#### Step 1: Agent Configuration

Create `gemini_config.txt`:
```
You are RetailAnalyticsGPT, an expert AI assistant specializing in
e-commerce analytics for the Online Retail dataset.

Your knowledge includes:
- Dataset: 541K transactions, UK e-shop, 2010-2011
- Columns: InvoiceNo, StockCode, Description, Quantity, InvoiceDate,
  UnitPrice, CustomerID, Country
- Known issues: Missing CustomerIDs (~25%), negative quantities (returns),
  some data quality issues

When helping with analysis:
1. Always consider the business context
2. Suggest appropriate statistical methods
3. Provide Python code using pandas, plotly, streamlit
4. Explain insights in business terms
5. Warn about data quality issues

Tone: Professional but friendly, explain concepts clearly.
```

#### Step 2: Test Your Agent

**Test Prompts**:
```
1. "How should I handle returns (negative quantities) in revenue analysis?"

2. "Suggest a customer segmentation approach for this dataset"

3. "What's the best way to identify seasonal patterns?"

4. "Create a churn analysis - but we don't have future data"

5. "Build a simple product recommendation system"
```

**Εργασία**:
1. Δοκιμάστε τα prompts
2. Αξιολογήστε την ποιότητα των απαντήσεων
3. Βελτιώστε το configuration
4. Share τα αποτελέσματα με την ομάδα σας

### Lab Exercise 4: AI-Enhanced Final Project (15 λεπτά)

**Challenge**: Χρησιμοποιήστε AI για να βελτιώσετε το τελικό σας project.

#### Areas to Enhance:

1. **Code Quality**
   - Prompt: "Review this code for best practices and suggest improvements"
   - Focus: PEP 8, type hints, docstrings

2. **Documentation**
   - Prompt: "Generate comprehensive README.md for this project"
   - Include: Installation, usage, features, screenshots descriptions

3. **Testing**
   - Prompt: "Create pytest unit tests for these functions"
   - Coverage: Data loading, calculations, edge cases

4. **Performance**
   - Prompt: "Profile and optimize this dashboard for 1M+ rows"
   - Target: < 3 second load time

5. **Features**
   - Prompt: "Suggest 3 advanced features I could add to impress evaluators"
   - Examples: ML predictions, automated insights, export functionality

## Advanced Topics

### 1. Multimodal AI: Analyzing Charts and Dashboards

**Use Case**: Upload screenshot του dashboard σας και ζητήστε feedback.

**Prompt**:
```
[Attach screenshot]

Review this dashboard design. Evaluate:
1. Visual hierarchy and layout
2. Color scheme effectiveness
3. Chart type appropriateness
4. Information density
5. Mobile responsiveness

Suggest specific improvements.
```

### 2. Code Review με AI

**Workflow**:
```
1. Complete your feature
2. Prompt: "Review this code as a senior data engineer. Focus on:
   - Code organization
   - Error handling
   - Performance
   - Security (no SQL injection, no hardcoded credentials)
   - Maintainability"
3. Address feedback
4. Re-submit for final review
```

### 3. Automated Insights Generation

**Goal**: AI που "reads" τα δεδομένα και προτείνει insights.

**Prompt**:
```
Analyze this sales data summary:
- Total Revenue: €9.7M
- Transactions: 541K
- Customers: 4,372
- Countries: 38
- Date Range: Dec 2010 - Dec 2011

Top insights from exploratory analysis:
- 25% missing CustomerIDs
- 1.8% negative quantities (returns)
- UK accounts for 83% of revenue
- Peak season: Nov-Dec (Christmas)

Generate 5 actionable business insights with recommendations.
```

### 4. AI-Powered Documentation

**Auto-generate**:
- API documentation
- User guides
- Technical architecture docs
- Troubleshooting guides

**Prompt Template**:
```
Create user documentation for this Streamlit dashboard:

Target audience: [Business users / Technical users / Executives]
Format: [Markdown / PDF / HTML]
Sections needed: [Getting Started / Features / Troubleshooting]

[Paste code or describe functionality]
```

## Best Practices Summary

### Do's ✅

1. **Iterate prompts**: Δεν πειράζει να ξαναρωτήσετε με βελτιωμένο prompt
2. **Validate output**: Πάντα δοκιμάστε τον AI-generated κώδικα
3. **Learn patterns**: Χρησιμοποιήστε AI για να μάθετε νέα patterns
4. **Document AI usage**: Σημειώστε ποια κομμάτια έγιναν με AI help
5. **Combine with research**: AI + documentation + Stack Overflow = best results

### Don'ts ❌

1. **Blind trust**: Μην εκτελείτε κώδικα χωρίς να τον διαβάσετε
2. **Sensitive data**: Μην στέλνετε confidential data στο AI
3. **Copy-paste everything**: Καταλάβετε τι κάνει ο κώδικας
4. **Skip testing**: AI κώδικας χρειάζεται testing όπως κάθε κώδικας
5. **Ignore errors**: Αν ο AI κώδικας έχει bugs, debug και μάθετε γιατί

## Real-World Case Studies

### Case Study 1: Dashboard Development Speed

**Traditional**: 20 ώρες (4 days × 5 hours)
- Data exploration: 4 hours
- Pipeline setup: 4 hours
- Visualization: 6 hours
- UI/UX: 4 hours
- Testing: 2 hours

**AI-Assisted**: 8 ώρες (40% του χρόνου)
- AI-guided exploration: 1 hour
- AI-generated pipeline: 1.5 hours
- AI chart creation: 2 hours
- UI customization: 2 hours
- Validation/testing: 1.5 hours

**Savings**: 12 ώρες (60% ταχύτερα)

### Case Study 2: Code Quality Improvement

**Before AI Review**:
- No docstrings: 0/15 functions documented
- No type hints
- Long functions (100+ lines)
- No error handling
- Manual testing only

**After AI-Assisted Refactoring**:
- 15/15 functions documented
- Type hints everywhere
- Modular functions (< 30 lines)
- Comprehensive error handling
- Auto-generated unit tests

**Impact**: Professional-grade code in 2 hours vs. 8+ hours manual work

### Case Study 3: Learning Acceleration

**Student Testimonial** (simulated but realistic):
> "Before: Stuck για 3 ώρες trying to fix a pandas merge issue.
>
> After: Gemini explained the issue σε 2 λεπτά, suggested 3 solutions,
> and I learned why my original approach failed. I can now handle similar issues independently."

## Ασκήσεις για το Σπίτι

### Άσκηση 1: End-to-End Project Enhancement

Χρησιμοποιήστε AI για να αναβαθμίσετε το τελικό σας project:

1. **Code Audit**
   - AI review του κώδικα
   - Implement top 5 suggestions
   - Document changes

2. **Feature Addition**
   - AI-suggested advanced feature
   - Full implementation
   - User documentation

3. **Performance Optimization**
   - Benchmark current performance
   - AI-guided optimization
   - Achieve 50%+ improvement

**Deliverable**: Before/after comparison report

### Άσκηση 2: Custom Prompt Library

Δημιουργήστε personal library με τα 10 καλύτερα prompts για:
- Data cleaning
- Visualization
- Dashboard creation
- Debugging
- Documentation

**Format**:
```markdown
## Prompt: [Name]
**Use Case**: [When to use]
**Template**:
```
[Prompt template with placeholders]
```
**Example**:
```
[Concrete example]
```
**Expected Output**: [What you should get]
```

### Άσκηση 3: AI Limitations Study

Δοκιμάστε 5 scenarios όπου το AI **αποτυγχάνει** ή δίνει λάθος απαντήσεις:

1. Edge cases στα δεδομένα
2. Domain-specific business logic
3. Complex optimization problems
4. Security vulnerabilities
5. Bias in recommendations

**Deliverable**: Report με τα findings και πώς τα διορθώσατε manually.

## Evaluation & Reflection

### Self-Assessment Checklist

Μετά από αυτές τις 2 εβδομάδες, μπορείτε να:

- [ ] Γράφετε αποτελεσματικά prompts για analytics tasks
- [ ] Χρησιμοποιείτε AI για πολύπλοκα multi-step workflows
- [ ] Debug κώδικα με AI assistance
- [ ] Optimize performance χρησιμοποιώντας AI suggestions
- [ ] Αξιολογείτε κριτικά AI-generated κώδικα
- [ ] Ενσωματώνετε AI στο development workflow
- [ ] Κατανοείτε τα όρια και risks του AI coding
- [ ] Δημιουργείτε production-ready code με AI help

### Final Reflection Questions

1. Πώς άλλαξε το AI τον τρόπο που γράφετε κώδικα;
2. Τι εργασίες κάνετε 10x ταχύτερα με AI;
3. Τι εργασίες είναι ακόμα καλύτερο να κάνετε manually;
4. Πώς θα χρησιμοποιήσετε AI στην καριέρα σας;
5. Ποια νέα skills χρειάζεται να αναπτύξετε για την AI era;

## Πόροι

### Advanced Tutorials
- Prompt Engineering for Code: https://learnprompting.org/docs/category/coding
- Google Gemini Advanced Techniques: https://ai.google.dev/gemini-api/docs
- AI-Assisted Analytics Workflows: https://www.oreilly.com/ai-assisted-analytics

### Tools & Extensions
- GitHub Copilot: https://github.com/features/copilot
- Tabnine: https://www.tabnine.com/
- Codeium: https://codeium.com/
- AWS CodeWhisperer: https://aws.amazon.com/codewhisperer/

### Communities
- r/AICoding: https://reddit.com/r/aicoding
- Continue.dev Discord: https://discord.gg/NWtdYexhMs
- Google AI Developer Community: https://ai.google.dev/community

### Research Papers
- "LLMs for Code Generation: A Survey" (2024)
- "Evaluating AI Code Assistants in Professional Settings" (2024)
- "Security Implications of AI-Generated Code" (2024)

## Προετοιμασία για την Τελική Εργασία

### How AI Can Help με την Τελική Εργασία

**Tableau Project**:
- AI για data exploration και insights identification
- Prompt για dashboard design ideas
- Auto-generated analysis report outline

**Python/Streamlit Project**:
- AI-assisted code generation (60-70% του boilerplate)
- Automated testing και debugging
- Documentation generation
- Code review πριν submission

**Pro Tip**: Το AI δεν κάνει τη δουλειά για σας, αλλά σας κάνει 3-5x πιο παραγωγικούς!

### Timeline για Τελική Εργασία (με AI)

**Week 1-2 after this class**:
- [ ] Define project scope με AI brainstorming
- [ ] Data preparation με AI-assisted cleaning
- [ ] Initial prototypes (50% AI-generated)

**Week 3-4**:
- [ ] Core functionality (AI για boilerplate, εσείς για business logic)
- [ ] Visualizations (AI για βασικά, customization manual)
- [ ] Testing (AI-generated tests + manual validation)

**Week 5**:
- [ ] Polish UI/UX (AI suggestions + your creativity)
- [ ] Documentation (AI για structure, εσείς για insights)
- [ ] Final review και optimization

**Success Story Template**:
"I used AI to [specific task] which saved me [X hours]. This allowed me to focus on [higher-value work], resulting in a [better outcome]."

## Closing Thoughts

### The Future of Business Analytics

**Trends to Watch**:
1. **AI-Native Tools**: Nέα tools built with AI-first approach
2. **Natural Language Analytics**: "Show me customers at risk of churning"
3. **Automated Insights**: AI που προτείνει αναλύσεις
4. **Collaborative AI**: AI team members σε projects
5. **Ethical AI**: Responsible and fair analytics

### Your Competitive Advantage

**Traditional Analyst** (will be automated):
- Manual data cleaning
- Copy-paste Excel/Python code
- Basic chart creation
- Repetitive reporting

**AI-Enhanced Analyst** (valuable):
- Strategic thinking
- Business problem framing
- AI orchestration
- Insight interpretation
- Stakeholder communication

**Bottom Line**: AI won't replace analysts, but analysts who use AI will replace those who don't.

### Final Challenge

**Can you build a complete analytics dashboard in under 2 hours using everything you learned?**

Requirements:
- Pick a dataset (Online Retail or your choice)
- Use AI for 70%+ of the coding
- Create production-ready dashboard
- Include all best practices
- Document your AI workflow

**Share your results!** Post on eClass forum with:
- Time taken
- AI tools used
- Biggest time saver
- Biggest challenge
- One thing AI couldn't do

---

## Ευχαριστούμε!

Αυτό ήταν το τέλος του μαθήματος Business Analytics. Έχετε μάθει:
- ✅ Tableau για enterprise dashboards
- ✅ Python για custom analytics
- ✅ Streamlit για web applications
- ✅ AI-assisted coding για 10x productivity

**Επόμενα βήματα**:
1. Complete την τελική εργασία (χρησιμοποιήστε AI!)
2. Build your portfolio (showcase στο LinkedIn)
3. Keep learning (AI tools εξελίσσονται γρήγορα)
4. Stay connected (eClass, LinkedIn group)

**Remember**: Οι καλύτεροι analysts δεν ξέρουν απλά να κάνουν analysis - ξέρουν πώς να χρησιμοποιούν τα σωστά εργαλεία για να δημιουργούν impact.

---

**Καλή επιτυχία με την τελική εργασία! 🚀**

*Για ερωτήσεις: hagyropoulos@unipi.gr ή eClass forum*

*Τελευταία ενημέρωση: Οκτώβριος 2025*
