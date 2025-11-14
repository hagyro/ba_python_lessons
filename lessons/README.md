# Business Analytics - Vibe Coding with Google Gemini CLI

## Επισκόπηση

Αυτός ο φάκελος περιέχει τα μαθήματα για τις **Εβδομάδες 12-13** του μαθήματος Επιχειρηματική Αναλυτική (Business Analytics). Αυτές οι δύο εβδομάδες εστιάζουν στο **AI-assisted coding** χρησιμοποιώντας το **Google Gemini CLI** μέσα στο **VS Code**.

## Δομή Μαθημάτων

### Εβδομάδα 12: Εισαγωγή στο AI-Assisted Coding
📁 **File**: `week_12_gemini_intro.md`

**Θέματα**:
- Τι είναι το vibe coding και γιατί είναι σημαντικό
- Setup του Google Gemini CLI στο VS Code
- Βασικές τεχνικές prompting για data analysis
- Hands-on exercises: Data exploration, visualization, code refactoring
- Best practices και ηθικά ζητήματα

**Διάρκεια**: 3 ώρες
- Θεωρία: 45 λεπτά
- Lab: 2 ώρες 15 λεπτά

**Προαπαιτούμενα**:
- VS Code εγκατεστημένο
- Python 3.11+
- Βασικές γνώσεις pandas/plotly (από Εβδομάδες 7-11)

### Εβδομάδα 13: Προηγμένες Τεχνικές Vibe Coding
📁 **File**: `week_13_advanced_vibe_coding.md`

**Θέματα**:
- Advanced prompt engineering για analytics
- Multi-step AI workflows
- Debugging και optimization με AI
- Custom analytics agents
- Ενσωμάτωση AI στο production workflow
- AI limitations και critical evaluation

**Διάρκεια**: 3 ώρες
- Θεωρία: 45 λεπτά
- Lab: 2 ώρες 15 λεπτά

**Ασκήσεις**:
- Complete dashboard development με AI
- AI-assisted debugging workshop
- Custom analytics agent creation
- Final project enhancement

## Μαθησιακοί Στόχοι (Συνολικά)

Μετά την ολοκλήρωση αυτών των δύο εβδομάδων, οι φοιτητές θα μπορούν να:

✅ Χρησιμοποιούν το Google Gemini CLI αποτελεσματικά στο VS Code
✅ Γράφουν αποτελεσματικά prompts για analytics tasks
✅ Επιταχύνουν την ανάπτυξη κώδικα κατά 3-5x
✅ Debug και optimize κώδικα με AI assistance
✅ Δημιουργούν production-ready dashboards με AI help
✅ Αξιολογούν κριτικά AI-generated κώδικα
✅ Κατανοούν τα όρια και τις δυνατότητες του AI coding

## Setup Instructions

### 1. Εγκατάσταση Google Gemini API

```bash
# Χρησιμοποιώντας pip
pip install google-generativeai

# Ή χρησιμοποιώντας uv (recommended)
uv pip install google-generativeai
```

### 2. API Key Configuration

1. Πηγαίνετε στο https://makersuite.google.com/app/apikey
2. Δημιουργήστε νέο API key (δωρεάν για φοιτητές)
3. Δημιουργήστε `.env` file:

```bash
# .env
GOOGLE_API_KEY=your_api_key_here
```

4. **ΣΗΜΑΝΤΙΚΟ**: Προσθέστε `.env` στο `.gitignore`

```bash
echo ".env" >> .gitignore
```

### 3. VS Code Extensions

Εγκαταστήστε τα παρακάτω extensions:
- **Google Gemini** (επίσημο)
- **Continue** (AI coding assistant)
- **Python** (ήδη εγκατεστημένο από προηγούμενα μαθήματα)

### 4. Δοκιμή Installation

Ανοίξτε το VS Code και πατήστε `Ctrl+I` (ή `Cmd+I` σε Mac) για να ανοίξει το Gemini chat.

## Χρήσιμοι Σύνδεσμοι

### Επίσημη Τεκμηρίωση
- [Google Gemini API Docs](https://ai.google.dev/docs)
- [Gemini for VS Code](https://marketplace.visualstudio.com/items?itemName=google.gemini)
- [Continue.dev Documentation](https://continue.dev/docs)

### Tutorials & Guides
- [Prompt Engineering Guide](https://www.promptingguide.ai/)
- [AI-Assisted Coding Best Practices](https://github.blog/ai-assisted-coding/)
- [Google AI Studio](https://makersuite.google.com/)

### Datasets
- [Online Retail Dataset](http://archive.ics.uci.edu/ml/datasets/online+retail) (χρησιμοποιείται στα labs)

## Δομή Αρχείων

```
lessons/
├── README.md                           # Αυτό το αρχείο
├── week_12_gemini_intro.md             # Εβδομάδα 12 μάθημα
├── week_13_advanced_vibe_coding.md     # Εβδομάδα 13 μάθημα
└── syllabus_addendum.md                # Ενημερωμένο syllabus
```

## Lab Exercises Overview

### Week 12 Labs
1. **Data Exploration με AI** (30 min)
   - Δημιουργία comprehensive exploration function
   - Comparison: Traditional vs AI-assisted approach

2. **Visualization με Natural Language** (30 min)
   - Interactive Plotly charts από prompts
   - Advanced customization

3. **Code Refactoring** (30 min)
   - Μετατροπή "βρώμικου" κώδικα σε production-ready
   - Best practices implementation

### Week 13 Labs
1. **Complete Dashboard με AI Workflow** (45 min)
   - End-to-end dashboard creation
   - Multi-step AI-assisted process

2. **AI-Assisted Debugging Workshop** (30 min)
   - Performance optimization
   - Memory leak fixes
   - Data quality issues

3. **Custom Analytics Agent** (30 min)
   - Δημιουργία domain-specific AI assistant
   - Testing και refinement

4. **Final Project Enhancement** (15 min)
   - Code quality improvements
   - Documentation generation
   - Performance optimization

## Αξιολόγηση

Αυτές οι εβδομάδες **δεν** έχουν ξεχωριστή αξιολόγηση, αλλά:

- Οι δεξιότητες που αποκτήθηκαν μπορούν να χρησιμοποιηθούν στην **Τελική Εργασία**
- Ενθαρρύνεται η χρήση AI για:
  - Ταχύτερη ανάπτυξη
  - Καλύτερη ποιότητα κώδικα
  - Comprehensive documentation
  - Testing και debugging

**Σημαντικό**: Πρέπει να **κατανοείτε** κάθε γραμμή AI-generated κώδικα που χρησιμοποιείτε!

## Best Practices Summary

### ✅ Do's

- Γράφετε συγκεκριμένα και λεπτομερή prompts
- Επαληθεύετε πάντα τον AI-generated κώδικα
- Χρησιμοποιήστε AI για μάθηση νέων patterns
- Δοκιμάζετε τον κώδικα πριν τον χρησιμοποιήσετε
- Τεκμηριώνετε τη χρήση AI όπου απαιτείται

### ❌ Don'ts

- Copy-paste χωρίς κατανόηση
- Εμπιστοσύνη σε AI για critical logic χωρίς validation
- Κοινοποίηση sensitive/confidential data
- Skip testing του AI-generated κώδικα
- Εξάρτηση 100% στο AI χωρίς να μάθετε

## Tips για Επιτυχία

1. **Start Simple**: Ξεκινήστε με απλά prompts και build up
2. **Iterate**: Δεν πειράζει να ξαναρωτήσετε με βελτιωμένο prompt
3. **Understand**: Πάντα καταλαβαίνετε τι κάνει ο κώδικας
4. **Test**: Validation is critical
5. **Learn**: Χρησιμοποιήστε AI για να μάθετε, όχι μόνο να παράγετε

## Συχνές Ερωτήσεις (FAQ)

### Q: Πρέπει να πληρώσω για το Google Gemini API;
**A**: Όχι! Υπάρχει δωρεάν tier που είναι αρκετό για το μάθημα.

### Q: Μπορώ να χρησιμοποιήσω άλλο AI tool (ChatGPT, Claude, etc.);
**A**: Ναι, οι αρχές είναι οι ίδιες. Απλά προτιμάμε Gemini για καλύτερη ενσωμάτωση με VS Code.

### Q: Θα θεωρηθεί "cheating" αν χρησιμοποιήσω AI στην τελική εργασία;
**A**: Όχι! Ενθαρρύνεται, αλλά πρέπει να καταλαβαίνετε και να μπορείτε να εξηγήσετε τον κώδικα.

### Q: Τι γίνεται αν το AI δώσει λάθος κώδικα;
**A**: Συμβαίνει! Γι' αυτό πάντα επαληθεύετε, δοκιμάζετε, και debug.

### Q: Πόσο χρόνο θα μου εξοικονομήσει το AI;
**A**: Συνήθως 40-60% για routine tasks. Αλλά το πιο σημαντικό: θα μάθετε ταχύτερα!

### Q: Πρέπει να αναφέρω ότι χρησιμοποίησα AI στην αναφορά μου;
**A**: Καλή πρακτική: Προσθέστε ένα section "Development Tools" όπου αναφέρετε AI assistance.

## Επικοινωνία

**Καθηγητής**: Χαράλαμπος Αγκυρόπουλος
**Email**: hagyropoulos@unipi.gr
**eClass**: https://eclass.unipi.gr/courses/OEP488/

**Για τεχνικά προβλήματα**: Χρησιμοποιήστε το eClass forum με:
- Λεπτομερή περιγραφή
- Error messages
- Screenshots
- OS και environment info

## Πρόσθετοι Πόροι

### Recommended Reading
- McKinney, W. (2022). *Python for Data Analysis*. O'Reilly
- Loth, A. (2019). *Visual Analytics with Tableau*. Wiley

### Video Tutorials
- Google Gemini API Quickstart
- VS Code AI Extensions Guide
- Prompt Engineering Masterclass

### Communities
- r/AICoding
- Continue.dev Discord
- Google AI Developer Community

## Ενημερώσεις

**v1.0** (Οκτώβριος 2025): Αρχική έκδοση
- Week 12: Introduction to AI-Assisted Coding
- Week 13: Advanced Vibe Coding Techniques

---

**Καλή μελέτη και coding! 🚀**

*"The best way to predict the future is to build it - with AI assistance!"*
