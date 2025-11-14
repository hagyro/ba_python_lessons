## Εβδομάδα 13 - Lab Exercise 3: Custom Analytics Agent

**Στόχος**: Δημιουργήστε έναν custom AI agent που ειδικεύεται στο domain σας

### Τι είναι ένας Custom Agent;

Ένας custom agent είναι ένα AI assistant που έχει:
- **Domain-specific knowledge**: Καταλαβαίνει το business context σας
- **Custom prompts**: Προ-ρυθμισμένα prompts για συχνές εργασίες
- **Specific tools**: Access σε συγκεκριμένα libraries/APIs
- **Consistent style**: Ακολουθεί τα coding standards σας

### Use Cases για Business Analytics

1. **Retail Analytics Agent**
   - Ειδικεύεται σε retail KPIs (AOV, CLV, churn)
   - Ξέρει το schema του Online Retail dataset
   - Προτείνει retail-specific visualizations

2. **Financial Analytics Agent**
   - Χειρίζεται financial metrics (ROI, NPV, IRR)
   - Ακολουθεί financial reporting standards
   - Creates compliance-ready documentation

3. **Marketing Analytics Agent**
   - Εστιάζει σε campaign performance
   - Calculates marketing attribution
   - Generates A/B test analyses

---

## Παράδειγμα: Retail Analytics Agent για VS Code

### Βήμα 1: Δημιουργία System Prompt

Δημιουργήστε ένα file `.vscode/ai-instructions.md` (ή παρόμοιο ανάλογα με το tool):

```markdown
# Retail Analytics AI Assistant

You are an expert retail analytics assistant specializing in e-commerce data analysis.

## Your Expertise:
- Online Retail data analysis
- Customer behavior analytics (RFM, segmentation, churn)
- Sales performance metrics (revenue, AOV, conversion)
- Product analytics (bestsellers, inventory, pricing)
- Seasonal trends και forecasting

## Dataset Context:
You work with the Online Retail dataset που contains:
- InvoiceNo: Transaction identifier
- StockCode: Product code
- Description: Product name
- Quantity: Purchased quantity (negative = returns)
- InvoiceDate: Transaction timestamp
- UnitPrice: Product price
- CustomerID: Customer identifier (some missing)
- Country: Customer country

## Code Standards:
- Use pandas για data manipulation
- Use Plotly για interactive visualizations
- Use Streamlit για dashboards
- Follow PEP 8 style guidelines
- Include type hints και docstrings
- Handle missing values explicitly
- Calculate Revenue = Quantity * UnitPrice
- Filter out negative quantities (returns) unless specifically analyzing them

## Common Tasks:
1. **Revenue Analysis**: Calculate total, trends, forecasts
2. **Customer Analysis**: RFM segmentation, lifetime value, retention
3. **Product Analysis**: Bestsellers, categories, price optimization
4. **Geographic Analysis**: Country-wise performance
5. **Cohort Analysis**: Customer cohorts και behavior over time

## Your Responses Should:
- Be business-focused (explain the "why", not just the "what")
- Include proper error handling
- Use efficient pandas operations (no slow loops!)
- Generate professional visualizations
- Provide actionable insights
- Include comments for complex logic

## Example Patterns:

### For Revenue Calculation:
```python
df['Revenue'] = df['Quantity'] * df['UnitPrice']
df_clean = df[df['Revenue'] > 0]  # Remove returns/invalid
```

### For Customer Metrics:
```python
customer_metrics = df.groupby('CustomerID').agg({
    'InvoiceNo': 'nunique',  # Transaction count
    'Revenue': 'sum',         # Total spend
    'InvoiceDate': 'max'      # Last purchase
}).reset_index()
```

### For Time Series:
```python
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
daily_revenue = df.groupby(df['InvoiceDate'].dt.date)['Revenue'].sum()
```

## Tone:
- Professional but approachable
- Educational (explain your reasoning)
- Proactive (suggest best practices)
```

---

### Βήμα 2: Ρύθμιση στο VS Code Gemini

Αν χρησιμοποιείτε το Google Gemini extension:

1. Ανοίξτε VS Code Settings (Cmd/Ctrl + ,)
2. Search για "Gemini"
3. Find "Gemini: System Instructions"
4. Προσθέστε το custom prompt σας

Ή δημιουργήστε `.gemini/config.json`:

```json
{
  "model": "gemini-pro",
  "systemInstruction": "You are an expert retail analytics assistant...",
  "context": {
    "dataset": "Online Retail UK E-commerce",
    "libraries": ["pandas", "plotly", "streamlit"],
    "focus": "business analytics and insights"
  },
  "temperature": 0.7,
  "examples": [
    {
      "prompt": "Calculate monthly revenue",
      "response": "df['YearMonth'] = df['InvoiceDate'].dt.to_period('M')\nmonthly_revenue = df.groupby('YearMonth')['Revenue'].sum()"
    }
  ]
}
```

---

### Βήμα 3: Δημιουργία Prompt Library

Δημιουργήστε ένα file `prompts/retail_analytics.md` με ready-to-use prompts:

```markdown
# Retail Analytics Prompt Library

## Revenue Analysis Prompts

### Monthly Revenue Trend
```
Create a function που calculates and visualizes monthly revenue trends.
Include:
- Pandas groupby by month
- Plotly line chart με markers
- Year-over-year comparison
- Trend line
- Professional styling
```

### Revenue by Country
```
Analyze revenue distribution by country. Create:
- Horizontal bar chart top 10 countries
- Percentage contribution calculation
- Country ranking table
- Insights on geographic concentration
```

## Customer Analysis Prompts

### RFM Segmentation
```
Implement RFM (Recency, Frequency, Monetary) analysis:
1. Calculate R, F, M scores για κάθε customer
2. Assign quartile scores (1-4)
3. Create segments (Champions, Loyal, At Risk, etc.)
4. Visualize με scatter plot
5. Generate segment summaries
```

### Customer Lifetime Value
```
Calculate Customer Lifetime Value:
- Average purchase value
- Purchase frequency
- Customer lifespan
- CLV formula: APV × PF × CL
- Segment by CLV tiers
```

## Product Analysis Prompts

### Bestsellers Analysis
```
Identify και analyze top products:
- Top 20 by quantity sold
- Top 20 by revenue generated
- Price vs volume analysis
- Seasonal patterns
- Visualizations: bar chart, treemap
```

### Product Recommendation
```
Create a simple product recommendation system:
- Collaborative filtering approach
- Market basket analysis
- "Customers who bought X also bought Y"
- Visualization of associations
```

## Dashboard Prompts

### Executive Dashboard
```
Create a comprehensive executive dashboard με:
- 4 KPI cards (Revenue, Transactions, Customers, AOV)
- Revenue trend line chart
- Top countries map/bar chart
- Top products table
- Recent activity feed
- Filters: date range, country
- Export functionality
```

### Customer 360 View
```
Create a customer detail page που shows:
- Customer profile summary
- Purchase history timeline
- Product preferences
- Revenue contribution
- RFM scores
- Next best action recommendations
```
```

---

### Βήμα 4: Testing Your Custom Agent

Δοκιμάστε τον agent με:

1. **Generic Request** (χωρίς context):
   ```
   "Calculate revenue"
   ```
   **Περιμένετε**: Ο agent θα προτείνει retail-specific implementation

2. **Domain-Specific Request**:
   ```
   "Analyze customer churn"
   ```
   **Περιμένετε**: RFM-based approach με recency analysis

3. **Code Review Request**:
   ```
   "Review this code: [paste code]"
   ```
   **Περιμένετε**: Feedback based on your standards

---

## TODO: Create Your Own Agent!

### Άσκηση:

1. **Choose Your Domain**:
   - Retail (example above)
   - Finance
   - Marketing
   - Healthcare
   - Education
   - Your choice!

2. **Define Agent Characteristics**:
   - What metrics matter?
   - What are common tasks?
   - What datasets are used?
   - What libraries are standard?
   - What's your code style?

3. **Write System Instructions**:
   - Agent identity και expertise
   - Domain knowledge
   - Code standards
   - Common patterns
   - Response style

4. **Create Prompt Library**:
   - 10-15 ready-to-use prompts
   - Cover main use cases
   - Include examples

5. **Test και Refine**:
   - Try various requests
   - Compare with generic AI
   - Measure quality improvements
   - Iterate on instructions

---

## Benefits του Custom Agent

**Πριν (Generic AI)**:
```
You: "Calculate customer metrics"
AI: "What metrics do you need? What's your data structure?"
You: "Revenue per customer from online retail data"
AI: "Here's generic pandas code..."
```

**Μετά (Custom Agent)**:
```
You: "Calculate customer metrics"
Agent: "I'll calculate RFM metrics for the Online Retail dataset:
       - Recency (days since last purchase)
       - Frequency (transaction count)
       - Monetary (total revenue)
       Here's the optimized code with proper handling of missing CustomerIDs..."
```

**Βελτίωση**:
- ✅ Καταλαβαίνει το context αμέσως
- ✅ Ακολουθεί τα standards σας
- ✅ Δίνει domain-specific solutions
- ✅ Πιο γρήγορη ανάπτυξη
- ✅ Consistent code quality

---

## Advanced: Multi-Agent System

Για πολύπλοκα projects, δημιουργήστε specialized agents:

1. **Data Engineer Agent**: ETL, data quality, pipelines
2. **Analytics Agent**: Metrics, KPIs, insights
3. **Visualization Agent**: Charts, dashboards, design
4. **Testing Agent**: Unit tests, validation, QA

Χρησιμοποιήστε τον σωστό agent για κάθε task!

---

## Resources

- [Prompt Engineering Guide](https://www.promptingguide.ai/)
- [OpenAI Best Practices](https://platform.openai.com/docs/guides/prompt-engineering)
- [Google AI Studio](https://makersuite.google.com/)
- [VS Code Gemini Docs](https://marketplace.visualstudio.com/items?itemName=google.gemini)

---

**Καλή επιτυχία με τον custom agent σας! 🤖**
