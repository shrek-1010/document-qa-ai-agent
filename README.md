# Document Q&A AI Agent

> **Enterprise-Ready Document Question Answering System**  
> Built with Multi-Modal LLM Integration and Semantic Retrieval
>
> *Stochastic Inc. Junior AI Engineer Assignment - B.Tech 2026*

---

## 🎯 Overview

An intelligent document question-answering system that processes multiple PDF documents, extracts structured content (including tables, equations, and figures), and provides accurate answers using Google's Gemini 2.5 Flash LLM with semantic retrieval.

**Key Capabilities:**
- 📄 Multi-modal PDF ingestion with structure preservation
- 🔍 Semantic search using sentence transformers
- 🤖 LLM-powered answer generation
- 📚 Bonus: Arxiv API integration for research paper discovery
- 💬 Interactive CLI interface

---

## ✨ Features

### Core Features (Assignment Requirements)

✅ **Document Ingestion Pipeline**
- Handles multiple PDF documents simultaneously
- Extracts text, tables, equations, and figures using `pymupdf4llm`
- Preserves document structure (titles, sections, abstracts, references)
- High accuracy content extraction

✅ **NLP-Powered Interface**
- **Direct Content Lookup**: "What is the conclusion of Paper X?"
- **Summarization**: "Summarize the methodology section"
- **Evaluation Extraction**: "What are the accuracy and F1-score reported?"

✅ **Enterprise-Grade Features**
- Context-aware query routing
- Semantic retrieval with cosine similarity
- Table-aware ranking boost
- Chunk-based processing for optimal LLM context

### Bonus Feature 🎁

✅ **Arxiv Integration**
- Search research papers by description
- Fetch paper metadata (title, authors, abstract, PDF link)
- Download papers to local corpus
- LLM function calling capability

---

## 🏗️ Architecture

```
┌─────────────────┐
│   User Query    │
└────────┬────────┘
         │
         ▼
┌─────────────────────────────────────────┐
│         Main Interactive CLI            │
│  ┌──────────┬──────────────────────┐   │
│  │ PDF Q&A  │  Arxiv Search       │   │
│  └──────────┴──────────────────────┘   │
└────┬──────────────────────┬─────────────┘
     │                      │
     ▼                      ▼
┌──────────────┐    ┌─────────────────┐
│ PDF Pipeline │    │  Arxiv Tool     │
└──────┬───────┘    └────────┬────────┘
       │                     │
       ▼                     ▼
  ┌────────┐          ┌────────────┐
  │Extract │          │ Search API │
  │  Text  │          │Download PDF│
  └───┬────┘          └─────┬──────┘
      │                     │
      ▼                     │
  ┌────────┐                │
  │ Parse  │                │
  │Sections│                │
  └───┬────┘                │
      │                     │
      ▼                     │
  ┌────────┐                │
  │ Route  │                │
  │ Query  │                │
  └───┬────┘                │
      │                     │
      ▼                     │
  ┌────────┐                │
  │ Chunk  │                │
  │  Text  │                │
  └───┬────┘                │
      │                     │
      ▼                     ▼
  ┌──────────────────────────┐
  │  Semantic Retrieval      │
  │  (Sentence Transformers) │
  └───────────┬──────────────┘
              │
              ▼
      ┌───────────────┐
      │  Gemini 2.5   │
      │     Flash     │
      └───────┬───────┘
              │
              ▼
      ┌───────────────┐
      │ Final Answer  │
      └───────────────┘
```

---

## 🚀 Setup Instructions

### Prerequisites
- Python 3.8 or higher
- Google AI Studio API Key ([Get it here](https://aistudio.google.com/app/apikey))

### Step 1: Clone the Repository
```bash
git clone <your-repository-url>
cd document-qa-ai-agent
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv

# Windows
.\venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

**Dependencies:**
- `google-genai` - Gemini LLM API
- `pymupdf4llm` - Multi-modal PDF extraction
- `sentence-transformers` - Semantic embeddings
- `arxiv` - Research paper API
- `scikit-learn` - Cosine similarity
- `python-dotenv` - Environment management

### Step 4: Configure API Key
Create a `.env` file in the project root:
```bash
GEMINI_API_KEY=your_api_key_here
```

### Step 5: Add Your PDFs
Place your PDF documents in the `data/pdfs/` directory.

---

## 💻 Usage

### Start the Application
```bash
python main.py
```

### Interactive Menu
```
============================================================
   DOCUMENT Q&A AI AGENT
   Powered by Gemini 2.5 Flash
============================================================
✅ Loaded 3 PDF document(s)

------------------------------------------------------------
MAIN MENU:
1. Query my documents
2. Search Arxiv papers
3. Exit
------------------------------------------------------------
Enter choice (1/2/3):
```

### Example 1: Query Documents
```bash
Enter choice (1/2/3): 1
📄 Enter your question: What is the grand total?

🔍 Query: What is the grand total?
============================================================
SEARCHING IN 3 DOCUMENT(S)...
============================================================

============================================================
ANSWER:
============================================================
The grand total is $1,234.56 as shown in the invoice summary.
============================================================
```

### Example 2: Search Arxiv
```bash
Enter choice (1/2/3): 2
📚 Enter search terms: BERT transformers

🔍 Searching for: BERT transformers
============================================================
ARXIV RESULTS:
============================================================
Found 3 papers:

1. BERT: Pre-training of Deep Bidirectional Transformers
   Authors: Jacob Devlin, Ming-Wei Chang, Kenton Lee, Kristina Toutanova
   Summary: We introduce a new language representation model called BERT...
   PDF: https://arxiv.org/pdf/1810.04805

2. Attention Is All You Need
   Authors: Ashish Vaswani, Noam Shazeer, Niki Parmar...
   Summary: We propose a new simple network architecture...
   PDF: https://arxiv.org/pdf/1706.03762
```

---

## 📁 Project Structure

```
document-qa-ai-agent/
├── main.py                    # Interactive CLI application
├── requirements.txt           # Python dependencies
├── .env                       # API keys (not in repo)
├── .env.template              # Template for API keys
│
├── agent/                     # AI agent logic
│   ├── query_router.py        # Routes queries to relevant sections
│   └── responder.py           # LLM answer generation
│
├── ingestion/                 # PDF processing
│   ├── pdf_loader.py          # Load PDFs from directory
│   ├── text_extractor.py      # Extract markdown from PDFs
│   └── section_parser.py      # Parse into structured sections
│
├── processing/                # Text processing
│   └── chunker.py             # Split text into chunks
│
├── retrieval/                 # Semantic search
│   └── semantic_retriever.py  # Find relevant chunks
│
├── tools/                     # External integrations
│   └── arxiv_tool.py          # Arxiv API integration (bonus)
│
└── data/
    └── pdfs/                  # Your PDF documents
```

---

## 📋 Assignment Requirements Coverage

### ✅ Core Requirements

| Requirement | Implementation | Status |
|------------|----------------|--------|
| **Multi-modal PDF ingestion** | `pymupdf4llm` for tables, equations, figures | ✅ |
| **Structure extraction** | Section parser preserves titles, sections, tables | ✅ |
| **Direct lookup** | Query router + semantic retrieval | ✅ |
| **Summarization** | LLM-powered with context-aware prompts | ✅ |
| **Evaluation extraction** | Table boost + specific query routing | ✅ |
| **Bonus: Arxiv API** | Full search + download + function calling | ✅ |

### ✅ Technical Excellence

- **LLM API Integration**: Google Gemini 2.5 Flash
- **Context Handling**: Chunk-based with overlap for continuity
- **Response Optimization**: Semantic ranking with table priority boost
- **Security**: API keys in environment variables
- **Code Quality**: Modular architecture, clear documentation

---

## 🔒 Security

- API keys stored in `.env` file (not committed to Git)
- `.gitignore` prevents sensitive data exposure
- `.env.template` provided for setup reference

---

## 🎥 Demo

A video demonstration (`.mp4`) showcasing all features is included with this submission, demonstrating:
- PDF document querying with all query types
- Arxiv paper search functionality
- Answer accuracy and response quality

---

## 👨‍💻 Developer

**[Thirumal Harshitha]**  
B.Tech 2026 | Gurunanak institute of technical campus  
Applying for: Junior AI Engineer at Stochastic Inc.

---

## 📄 License

This project was developed as an assignment for Stochastic Inc. recruitment process.

---

**Built with ❤️ using Google Gemini 2.5 Flash**
