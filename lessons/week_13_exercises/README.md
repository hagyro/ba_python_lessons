# Εβδομάδα 13 - Ασκήσεις: Προηγμένες Τεχνικές Vibe Coding

## Επισκόπηση

Αυτές οι ασκήσεις συνοδεύουν το μάθημα της Εβδομάδας 13 και εστιάζουν σε προηγμένες τεχνικές AI-assisted development για production-ready applications.

## Προαπαιτούμενα

- ✅ Ολοκληρωμένες οι ασκήσεις της Εβδομάδας 12
- ✅ Google Gemini CLI configured και tested
- ✅ Streamlit installed (`pip install streamlit`)
- ✅ Familiar με multi-file projects
- ✅ Online Retail dataset ready

## Δομή Ασκήσεων

### 1. Complete Dashboard με AI Workflow (45 λεπτά)
📁 **Folder**: `dashboard_starter/`

**Στόχος**: Δημιουργήστε ένα production-ready Streamlit dashboard χρησιμοποιώντας multi-step AI workflow

**Structure**:
```
dashboard_starter/
├── app.py                     # Main entry point
├── pages/
│   ├── 1_Overview.py         # Overview page
│   ├── 2_Products.py         # Product analysis
│   └── 3_Customers.py        # Customer insights
└── utils/
    ├── data_loader.py        # Data loading με caching
    └── visualizations.py     # Reusable chart functions
```

**Workflow**:
1. **Planning με AI** (10 λεπτά)
   - Prompt: "Design the structure για an analytics dashboard"
   - Define components και responsibilities

2. **Data Layer** (10 λεπτά)
   - Implement `data_loader.py` με caching
   - Handle data quality issues
   - Create filter functions

3. **Visualization Layer** (15 λεπτά)
   - Create reusable chart functions στο `visualizations.py`
   - Professional styling
   - Interactive features

4. **Application Layer** (10 λεπτά)
   - Build `app.py` home page
   - Create multi-page structure
   - Add sidebar filters
   - Display KPIs

**Learning Goals**:
- Multi-step AI-assisted development
- Modular code organization
- Streamlit caching strategies
- Production-ready patterns

**Run**:
```bash
cd dashboard_starter
streamlit run app.py
```

---

### 2. AI-Assisted Debugging Workshop (30 λεπτά)
📁 **Folder**: `debugging_workshop/`

**Στόχος**: Χρησιμοποιήστε AI για να βρείτε και να διορθώσετε bugs και performance issues

**Files**:
- `slow_code.py` - Performance bottlenecks (50-100x slower από το optimal!)
- `buggy_code.py` - Logic errors, data quality issues

#### Part A: Performance Optimization (15 λεπτά)

**Προβλήματα**:
1. **Slow loops** instead of vectorization
2. **Memory leaks** από unnecessary data copies
3. **No caching** για expensive operations

**Process**:
```python
# 1. Measure current performance
python slow_code.py  # Note the time

# 2. Ask Gemini
Prompt: "Analyze this code for performance bottlenecks.
        Suggest optimizations using pandas vectorization."

# 3. Implement suggestions

# 4. Compare results
# Target: 50-100x speedup!
```

#### Part B: Bug Fixing (15 λεπτά)

**Bug Types**:
- Division by zero
- Type confusion
- Logic errors
- Data filtering issues
- Date handling problems
- Missing data handling
- String comparison issues
- Aggregation errors

**Process**:
```python
# 1. Run buggy code
python buggy_code.py  # See the errors

# 2. For each bug:
Prompt: "Debug this function and explain the issue:
        [paste function]"

# 3. Fix and test

# 4. Verify με test cases
```

**Learning Goals**:
- AI-assisted debugging workflow
- Performance profiling
- Common bug patterns
- Vectorization techniques

---

### 3. Custom Analytics Agent (30 λεπτά)
📁 **Folder**: `custom_agent/`

**Στόχος**: Δημιουργήστε έναν domain-specific AI agent που ειδικεύεται στο Business Analytics

**File**: `agent_config_example.md` - Complete guide και examples

**Τι θα κάνετε**:

1. **Choose Your Domain** (5 λεπτά)
   - Retail (example provided)
   - Finance
   - Marketing
   - Healthcare
   - Your choice!

2. **Define Agent Characteristics** (10 λεπτά)
   - What metrics matter?
   - Common tasks?
   - Standard datasets?
   - Preferred libraries?
   - Code standards?

3. **Write System Instructions** (10 λεπτά)
   - Agent identity και expertise
   - Domain knowledge
   - Code patterns
   - Response style
   - Examples

4. **Create Prompt Library** (10 λεπτά)
   - 10-15 ready-to-use prompts
   - Cover main use cases
   - Include context

5. **Test και Refine** (5 λεπτά)
   - Try various requests
   - Compare quality
   - Iterate

**Example**:
```markdown
# Retail Analytics Agent

You are an expert retail analytics assistant...

## Your Expertise:
- RFM analysis
- Customer segmentation
- Sales forecasting
- Inventory optimization

## Dataset Context:
Working with Online Retail dataset...

## Code Standards:
- Use pandas groupby for aggregations
- Plotly for visualizations
- Type hints and docstrings
- Handle missing CustomerIDs explicitly

[See full example in agent_config_example.md]
```

**Learning Goals**:
- Customizing AI for specific domains
- Creating effective system prompts
- Building prompt libraries
- Improving AI consistency

---

### 4. Final Project Enhancement (15 λεπτά)
📁 **Folder**: `final_project_example/`

**Στόχος**: Χρησιμοποιήστε όλα τα AI tools για να βελτιώσετε υπάρχοντα projects

**Enhancement Areas**:

1. **Code Quality** (5 λεπτά)
   ```
   Prompt: "Review αυτόν τον κώδικα για code quality issues.
           Suggest improvements για readability, maintainability,
           and performance."
   ```

2. **Documentation** (5 λεπτά)
   ```
   Prompt: "Generate comprehensive documentation για αυτό το project:
           - README.md με setup instructions
           - Docstrings για όλες τις functions
           - Inline comments για complex logic
           - Usage examples"
   ```

3. **Testing** (5 λεπτά)
   ```
   Prompt: "Create unit tests για αυτές τις functions.
           Include:
           - Happy path tests
           - Edge cases (empty data, nulls)
           - Error handling tests
           Use pytest framework."
   ```

**Learning Goals**:
- End-to-end AI-assisted workflow
- Quality improvement με AI
- Documentation automation
- Test generation

---

## Multi-Step AI Workflow Example

### Scenario: Building a Customer Analytics Dashboard

**Step 1: Requirements Analysis**
```
You: "I need to build a customer analytics dashboard. What should I include?"

AI: "For a comprehensive customer dashboard, consider:
1. KPIs: Total customers, Active customers, Churn rate, CLV
2. Segmentation: RFM analysis, cohorts
3. Visualizations: Revenue by segment, retention curves
4. Filters: Date range, customer type, geographic
[detailed suggestions...]"
```

**Step 2: Data Pipeline**
```
You: "Create a data loading function για customer data με:
- Caching for performance
- Calculate RFM scores
- Handle missing CustomerIDs
- Add derived features (recency, frequency, monetary)"

AI: [Generates efficient data pipeline code]
```

**Step 3: Visualization Layer**
```
You: "Create a reusable function για RFM scatter plot με Plotly.
Include segment colors, interactive tooltips, professional styling."

AI: [Generates visualization function]
```

**Step 4: Application Integration**
```
You: "Create a Streamlit page που uses these components.
Add filters, KPI cards, και RFM scatter plot."

AI: [Generates Streamlit page code]
```

**Step 5: Refinement**
```
You: "Add error handling, improve performance με caching,
and generate docstrings."

AI: [Enhances code]
```

**Result**: Production-ready dashboard σε 30 λεπτά αντί για 4-5 ώρες! 🚀

---

## Advanced Prompt Engineering Patterns

### 1. Chain of Thought
```
"Step by step, create a customer segmentation analysis:
1. First, calculate RFM scores
2. Then, assign quantile labels
3. Next, create segment definitions
4. Finally, visualize segments
5. Generate insights for each segment"
```

### 2. Few-Shot Learning
```
"I need KPI cards like these examples:

Example 1: Total Revenue
- Large number display: £1.2M
- Percentage change: +15.3% ↑ (green)
- Comparison text: 'vs last month'

Example 2: Active Customers
- Count: 1,234
- Percentage: +5.2% ↑
- Status indicator

Create similar cards for: AOV, Churn Rate, CLV"
```

### 3. Persona-Based
```
"Act as a senior data engineer at Amazon.
Create a robust ETL pipeline για retail data που:
- Handles missing values intelligently
- Validates data quality
- Optimizes for performance
- Includes proper logging
Use industry best practices."
```

### 4. Constraint-Based
```
"Create a dashboard με these constraints:
- Must load in < 3 seconds
- Mobile-responsive
- Accessible (WCAG 2.1)
- Works με 100K+ rows
- Uses only pandas και plotly (no other deps)"
```

---

## Tips για Production-Ready Code

### ✅ Always Include

1. **Error Handling**
   ```python
   try:
       df = load_data(path)
   except FileNotFoundError:
       st.error("Dataset not found!")
       return
   ```

2. **Type Hints**
   ```python
   def calculate_revenue(df: pd.DataFrame) -> float:
       """Calculate total revenue"""
       return float(df['Revenue'].sum())
   ```

3. **Docstrings**
   ```python
   def segment_customers(df: pd.DataFrame) -> pd.DataFrame:
       """
       Segment customers using RFM analysis

       Args:
           df: DataFrame με customer transactions

       Returns:
           DataFrame με RFM scores και segments
       """
   ```

4. **Input Validation**
   ```python
   if df.empty:
       raise ValueError("Empty DataFrame")
   if 'CustomerID' not in df.columns:
       raise ValueError("Missing CustomerID column")
   ```

5. **Logging**
   ```python
   import logging
   logger.info(f"Loaded {len(df)} transactions")
   logger.warning(f"Found {missing_count} missing values")
   ```

---

## Performance Benchmarks

### Before AI Optimization:
```python
# Slow loop-based approach
for i in range(len(df)):
    customer_data = df[df['CustomerID'] == df.iloc[i]['CustomerID']]
    total = customer_data['Revenue'].sum()
    ...
# Time: 45.2 seconds για 100K rows
```

### After AI Optimization:
```python
# Vectorized approach
customer_metrics = df.groupby('CustomerID').agg({
    'Revenue': 'sum',
    'InvoiceNo': 'nunique',
    'InvoiceDate': 'max'
})
# Time: 0.4 seconds για 100K rows
# Speedup: 113x faster! 🚀
```

---

## Common Pitfalls & Solutions

### Pitfall 1: Trusting AI Blindly
```
❌ Bad: Copy-paste χωρίς review
✅ Good: Read, understand, test, then use
```

### Pitfall 2: Vague Prompts
```
❌ Bad: "Make it better"
✅ Good: "Optimize performance by using pandas vectorization instead of loops"
```

### Pitfall 3: Ignoring Edge Cases
```
❌ Bad: AI code που δεν handles nulls
✅ Good: Ask AI: "Add handling για missing CustomerIDs και empty DataFrames"
```

### Pitfall 4: No Testing
```
❌ Bad: Assume AI code is correct
✅ Good: Write tests ή ask AI: "Generate unit tests για αυτή τη function"
```

---

## Evaluation Checklist

Για κάθε exercise, ελέγξτε:

**Functionality**:
- [ ] Code runs χωρίς errors
- [ ] Produces expected output
- [ ] Handles edge cases

**Quality**:
- [ ] Well-organized και modular
- [ ] Proper naming conventions
- [ ] Type hints και docstrings
- [ ] Error handling

**Performance**:
- [ ] Efficient pandas operations
- [ ] Appropriate caching
- [ ] Fast load times (< 3s)

**Understanding**:
- [ ] You can explain every line
- [ ] You can modify το code
- [ ] You can debug issues

---

## Next Steps

Μετά από αυτές τις ασκήσεις:

1. **Apply στην Τελική Εργασία**
   - Use AI για faster development
   - Better code quality
   - Comprehensive documentation
   - Automated testing

2. **Build Portfolio Projects**
   - Use learned techniques
   - Create production-ready apps
   - Showcase AI-assisted workflow

3. **Continue Learning**
   - Experiment με advanced prompts
   - Try different AI tools
   - Build custom agents για your domain
   - Share learnings με peers

---

## Resources

- [Week 13 Lesson Material](../week_13_advanced_vibe_coding.md)
- [Week 12 Exercises](../week_12_exercises/) - Foundation
- [Streamlit Docs](https://docs.streamlit.io)
- [Prompt Engineering Guide](https://www.promptingguide.ai/)
- [Dataset Instructions](../datasets/README.md)

---

## Help & Questions

- **Technical Issues**: eClass forum
- **AI Not Working**: Check API quota, restart VS Code
- **Conceptual Questions**: Office hours
- **Project Ideas**: Discuss με καθηγητή

---

**Καλή επιτυχία! 🚀**

*Remember: AI is a powerful tool, but YOU are the architect.
The goal is to build better software faster, while learning deeply.*
