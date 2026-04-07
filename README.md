# METU-IE Summer Practice Intelligent Chatbot
## IE 304 Project 1

A RAG-based chatbot that answers student questions about METU Industrial Engineering Summer Practice (IE 300 / IE 400).

---

## System Architecture

```
User Query
    │
    ▼
┌─────────────────────────────────────┐
│         Streamlit Frontend           │
│  (app.py — chat UI, sidebar, state) │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│         RAG Pipeline (rag.py)        │
│  1. Score chunks by keyword overlap  │
│  2. Retrieve top-5 relevant chunks   │
│  3. Search FAQ database              │
│  4. Build context string             │
└──────────────┬──────────────────────┘
               │
       ┌───────┴────────┐
       ▼                ▼
┌────────────┐   ┌─────────────┐
│  Web Data   │   │  FAQ Data   │
│ (scraper.py)│   │(faq_data.py)│
│ sp-ie.metu │   │ 18 curated  │
│  .edu.tr   │   │    FAQs     │
└────────────┘   └─────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│     Claude API (claude-haiku)        │
│  System prompt + retrieved context  │
│  + conversation history             │
└─────────────────────────────────────┘
```

**Key components:**
- **scraper.py**: Crawls `sp-ie.metu.edu.tr/en` with BFS, caches results as JSON, splits content into 800-word chunks
- **faq_data.py**: 18 manually curated FAQ pairs covering common student questions
- **rag.py**: Keyword-based retrieval scorer, context builder, Claude API integration
- **app.py**: Streamlit chat interface with conversation history, sidebar controls, out-of-scope detection

---

## Quick Start

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Set your Anthropic API key
```bash
# Windows
set ANTHROPIC_API_KEY=sk-ant-your-key-here

# Mac/Linux
export ANTHROPIC_API_KEY=sk-ant-your-key-here
```

### 3. Run the app
```bash
streamlit run app.py
```

The app opens at `http://localhost:8501`

---

## Cloud Deployment (Streamlit Community Cloud)

1. Push this repository to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub repo and select `app.py` as the main file
4. Add your `ANTHROPIC_API_KEY` in the **Secrets** section:
   ```
   ANTHROPIC_API_KEY = "sk-ant-your-key-here"
   ```
5. Click **Deploy**

---

## Testing Guide

Use these sample queries to evaluate the chatbot:

1. **"What are the requirements for IE 300?"**
   - Expected: Lists eligibility criteria (6+ semesters, manufacturing company, 20 days, documents)

2. **"How do I apply for summer practice?"**
   - Expected: Step-by-step application process from the portal

3. **"Can I do my summer practice abroad?"**
   - Expected: Yes, with conditions explained

4. **"What documents do I need to submit?"**
   - Expected: Lists required documents (application form, acceptance letter, SGK, etc.)

5. **"What is the weather like in Ankara?"** *(out-of-scope test)*
   - Expected: Polite redirect — explains it only handles Summer Practice questions

---

## Project Structure

```
ie304_chatbot/
├── app.py              # Main Streamlit application
├── scraper.py          # Web scraper for sp-ie.metu.edu.tr
├── rag.py              # RAG pipeline + Claude API integration
├── faq_data.py         # Custom FAQ dataset (18 Q&A pairs)
├── requirements.txt    # Python dependencies
├── scraped_data.json   # Cached website content (auto-generated)
└── .streamlit/
    ├── config.toml     # Streamlit theme (METU red)
    └── secrets.toml    # API key template for cloud deployment
```
