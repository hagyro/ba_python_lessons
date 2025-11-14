# Εβδομάδα 12 - Ασκήσεις: Εισαγωγή στο AI-Assisted Coding

## Επισκόπηση

Αυτές οι ασκήσεις συνοδεύουν το μάθημα της Εβδομάδας 12 και εστιάζουν στη χρήση του Google Gemini CLI για AI-assisted coding.

## Προαπαιτούμενα

Βεβαιωθείτε ότι έχετε:
- ✅ VS Code εγκατεστημένο
- ✅ Python 3.11+
- ✅ Google Gemini CLI configured (δείτε το main lesson file)
- ✅ pandas, plotly libraries installed
- ✅ Online Retail dataset downloaded (δείτε `../datasets/README.md`)

## Δομή Ασκήσεων

### 1. Data Exploration (30 λεπτά)
📁 **Folder**: `data_exploration/`

**Στόχος**: Δημιουργήστε comprehensive data exploration function με AI assistance

**Files**:
- `starter_code.py` - Το template κώδικα με TODOs
- `solution.py` - Παράδειγμα λύσης (δείτε το μόνο αν χρειαστεί!)

**Τι θα κάνετε**:
1. Χρησιμοποιήστε Gemini για να δημιουργήσετε την `explore_retail_data()` function
2. Η function πρέπει να:
   - Load και analyze το dataset
   - Show basic statistics
   - Identify data quality issues
   - Calculate key metrics
   - Return structured report
3. Συγκρίνετε τον χρόνο με traditional approach (Google + Stack Overflow)

**Learning Goals**:
- Πώς να γράφετε effective prompts για code generation
- Πώς να validate AI-generated code
- Πώς να customize και improve AI solutions

---

### 2. Visualization με Natural Language (30 λεπτά)
📁 **Folder**: `visualization/`

**Στόχος**: Δημιουργήστε interactive Plotly charts χρησιμοποιώντας natural language prompts

**Files**:
- `starter_code.py` - Templates με suggested prompts
- `solution.py` - Example implementations

**Τι θα κάνετε**:
1. **Monthly Revenue Chart**: Line chart με trends
2. **Top Countries Chart**: Horizontal bar chart
3. **Category Distribution**: Pie chart
4. **BONUS: Combined Dashboard**: Multi-panel dashboard

Για κάθε chart:
- Χρησιμοποιήστε το provided natural language prompt
- Paste στο Gemini (Ctrl+I / Cmd+I)
- Review και customize το generated code
- Test τα visualizations

**Learning Goals**:
- Natural language → code translation
- Iterative refinement (βελτιώστε τα prompts)
- Chart customization και styling
- Interactive features (hover, zoom, filter)

---

### 3. Code Refactoring (30 λεπτά)
📁 **Folder**: `refactoring/`

**Στόχος**: Μετατρέψτε "βρώμικο" κώδικα σε production-ready code με AI assistance

**Files**:
- `messy_code.py` - Κώδικας με πολλά προβλήματα
- `clean_code.py` - Refactored version με best practices

**Τι θα κάνετε**:
1. Διαβάστε το `messy_code.py` και εντοπίστε προβλήματα:
   - Κακά ονόματα μεταβλητών
   - Χωρίς type hints/docstrings
   - Αργοί loops αντί για vectorization
   - Magic numbers
   - Χωρίς error handling
   - Nested loops (O(n²) complexity)

2. Χρησιμοποιήστε Gemini για να refactor:
   - Prompt: "Refactor αυτόν τον κώδικα με best practices"
   - Review τις προτάσεις
   - Εφαρμόστε improvements
   - Compare performance (πριν vs μετά)

**Learning Goals**:
- Identifying code smells
- Best practices (naming, documentation, efficiency)
- Performance optimization με vectorization
- Error handling patterns

---

## Πώς να Χρησιμοποιήσετε τις Ασκήσεις

### Workflow

1. **Ξεκινήστε με το Starter Code**
   ```bash
   cd data_exploration
   code starter_code.py
   ```

2. **Ανοίξτε Gemini Chat**
   - Press `Ctrl+I` (Windows/Linux) ή `Cmd+I` (Mac)
   - Ή click το Gemini icon στο sidebar

3. **Copy το Suggested Prompt**
   - Κάθε TODO έχει ένα suggested prompt
   - Copy-paste στο Gemini chat

4. **Review το Generated Code**
   - ⚠️ ΜΗΝ copy-paste τυφλά!
   - Διαβάστε και καταλάβετε τον κώδικα
   - Ελέγξτε για errors ή inefficiencies

5. **Customize και Test**
   - Προσαρμόστε το code στις ανάγκες σας
   - Add comments
   - Test με το dataset σας

6. **Compare με Solution**
   - Μόνο αν κολλήσετε!
   - Η δική σας λύση μπορεί να είναι διαφορετική και εξίσου καλή

---

## Tips για Επιτυχία

### ✅ Do's

- **Write Specific Prompts**: Όσο πιο λεπτομερές το prompt, τόσο καλύτερο το αποτέλεσμα
  ```
  ❌ Bad: "Create a chart"
  ✅ Good: "Create an interactive Plotly line chart showing monthly revenue trends
           με markers, hover info, and professional blue styling"
  ```

- **Iterate**: Αν το πρώτο αποτέλεσμα δεν είναι τέλειο, refine το prompt
  ```
  "That's good, but please add error handling and type hints"
  ```

- **Understand the Code**: Διαβάστε κάθε γραμμή πριν το χρησιμοποιήσετε

- **Test Incrementally**: Test μικρά κομμάτια κώδικα, όχι όλα μαζί

- **Learn from AI**: Δείτε πώς το AI λύνει προβλήματα - μάθετε νέα patterns

### ❌ Don'ts

- **Don't Blindly Copy-Paste**: Καταλάβετε τι κάνει ο κώδικας

- **Don't Trust Everything**: To AI μπορεί να κάνει λάθη - validate!

- **Don't Skip Testing**: Πάντα test τον AI-generated κώδικα

- **Don't Share Sensitive Data**: Μην paste confidential information στο AI

- **Don't Give Up**: Αν το AI δεν σας δίνει το σωστό αποτέλεσμα, προσπαθήστε ξανά με καλύτερο prompt

---

## Comparison: Traditional vs AI-Assisted

### Traditional Approach
```
1. Google: "pandas calculate monthly revenue"
2. Read Stack Overflow answers
3. Copy example code
4. Adapt to your data structure
5. Debug syntax errors
6. Google error messages
7. Try again...
⏱️ Time: 20-30 λεπτά
```

### AI-Assisted Approach
```
1. Describe what you need σε natural language
2. Review generated code
3. Ask for modifications if needed
4. Test
⏱️ Time: 3-5 λεπτά
```

**Speedup**: 5-10x faster! 🚀

---

## Evaluation Criteria

Αυτές οι ασκήσεις **δεν** αξιολογούνται, αλλά χρησιμοποιήστε τα skills στην Τελική Εργασία!

**Good Solution Indicators**:
- ✅ Code λειτουργεί χωρίς errors
- ✅ Handles edge cases (missing data, empty DataFrames)
- ✅ Efficient (no slow loops για large data)
- ✅ Well-documented (comments, docstrings)
- ✅ Follows best practices (naming, typing, organization)
- ✅ **You understand every line!**

---

## Troubleshooting

### Issue: Gemini not responding
- Check API key configuration
- Verify internet connection
- Restart VS Code
- Check API quota (free tier limits)

### Issue: Generated code has errors
- Read the error message
- Ask Gemini: "Fix this error: [paste error]"
- Check data types και structure
- Verify library versions

### Issue: Slow performance
- Check if using loops instead of vectorization
- Profile code με `%%timeit` (Jupyter) ή `time.time()`
- Ask Gemini: "Optimize this code for performance"

### Issue: Can't find dataset
- See `../datasets/README.md` για download instructions
- Use sample data για testing (provided in solutions)

---

## Next Steps

Μετά από αυτές τις ασκήσεις:
1. ✅ Εξασκηθείτε με το δικό σας data
2. ✅ Δημιουργήστε custom prompts για τα tasks σας
3. ✅ Προετοιμαστείτε για Εβδομάδα 13 (advanced techniques)
4. ✅ Χρησιμοποιήστε AI assistance στην Τελική Εργασία

---

## Resources

- [Week 12 Lesson Material](../week_12_gemini_intro.md)
- [Dataset Instructions](../datasets/README.md)
- [Google Gemini Docs](https://ai.google.dev/docs)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Plotly Documentation](https://plotly.com/python/)

---

## Help & Questions

- **Technical Issues**: eClass forum
- **Dataset Problems**: Check `../datasets/README.md`
- **Gemini Setup**: See Week 12 lesson notes
- **Conceptual Questions**: Office hours

---

**Καλή επιτυχία! 🚀**

*Remember: The goal is not just to get working code, but to LEARN how to collaborate effectively with AI!*
