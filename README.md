# 🚀 Endee-Powered RAG System (AI Document Intelligence Assistant)

A production-style Retrieval-Augmented Generation (RAG) system that combines **Endee Vector Database** with a **local Large Language Model (Ollama)** to build an intelligent, context-aware question-answering system over documents.

This project demonstrates real-world AI system design involving embeddings, vector search, semantic retrieval, and LLM-based reasoning.

---

## 📌 Problem Statement

Traditional keyword-based search fails to understand semantic meaning in documents.

This system solves that by enabling:
- Natural language querying over documents
- Context-aware retrieval using vector similarity
- LLM-generated intelligent responses grounded in retrieved data

---

## 🧠 System Architecture


User Query
↓
Query Embedding (Sentence Transformers)
↓
Endee Vector Database (Semantic Search)
↓
Top-K Relevant Chunks Retrieved
↓
Context Construction
↓
Local LLM (Ollama: Llama 3.2 / Mistral)
↓
Final AI-Generated Response


---

## ⚙️ Tech Stack

- **Python** – Core backend logic  
- **Flask** – Lightweight web server  
- **Sentence Transformers** – Embedding generation  
- **Endee Vector Database** – Semantic storage & retrieval layer  
- **Ollama (LLMs)** – Local inference (Llama / Mistral)  
- **PyPDF2** – Document parsing  
- **NumPy** – Vector operations  

---

## ✨ Key Features

- 🔍 Semantic search over documents (not keyword-based)
- 🧠 LLM-powered contextual answering
- ⚡ Fast local inference using Ollama
- 🗄️ Endee vector database integration for scalable retrieval
- 📄 PDF-based knowledge ingestion pipeline
- 🧩 Modular and extensible RAG architecture
- 💻 Lightweight Flask-based UI for interaction

---

## 🏗️ Project Structure


endee-rag-project/
│
├── app/
│ ├── routes.py # API endpoints (Flask)
│ ├── rag.py # Core retrieval + generation logic
│ ├── endee_store.py # Endee vector DB integration layer
│
├── data/
│ └── sample.pdf # Input knowledge source
│
├── ingest.py # Embedding + indexing pipeline
├── run.py # Flask application entry point
├── requirements.txt
└── README.md


---

## 🚀 Installation & Setup

### 1. Clone repository

```bash
git clone https://github.com/your-username/endee-rag-project.git
cd endee-rag-project
```

---

### 2. Create virtual environment

```bash
python -m venv venv
source venv/bin/activate
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Setup Ollama (Local LLM Runtime)

```bash
ollama serve
```

Pull a lightweight model:

```bash
ollama pull llama3.2:3b
```

---

## ▶️ Execution Flow

### Step 1: Ingest documents

```bash
python ingest.py
```

### Step 2: Start application

```bash
python run.py
```

### Step 3: Access UI

```
http://127.0.0.1:8000
```

---

## 💡 Core Technical Highlights

### 🧠 Retrieval-Augmented Generation (RAG)
The system enhances LLM responses by grounding them in retrieved document context instead of relying solely on model memory.

---

### 🗄️ Endee Vector Database Integration
Endee is used as the **primary vector storage layer**, responsible for:
- Storing document embeddings
- Performing semantic similarity search
- Returning top-k relevant context chunks

---

### ⚡ Local LLM Inference (Ollama)
All inference is performed locally using Ollama, ensuring:
- Low latency
- No API cost
- Full data privacy

---

## 📊 Performance Optimizations

- Lightweight embedding model (MiniLM) for fast encoding
- Top-K retrieval limiting unnecessary context overhead
- Reduced prompt size for faster LLM inference
- Local GPU acceleration (Metal on Apple M-series)

---

## 🎯 Real-World Use Cases

- AI-powered document Q&A systems
- Enterprise knowledge search engines
- Internal company assistants
- Legal/technical document querying systems
- Academic research assistants

---

## 🔮 Future Improvements

- Multi-document ingestion support
- Reranking layer for improved retrieval quality
- Streaming LLM responses
- Cloud deployment (Docker + Railway/Render)
- Authentication + user sessions
- Advanced observability (logs + tracing)

---

## 🧑‍💻 Key Learning Outcome

This project demonstrates:
- End-to-end RAG system design
- Vector database integration (Endee)
- Practical LLM orchestration
- Real-world AI system engineering tradeoffs

---

## 🏁 Status

✔ Fully functional RAG pipeline  
✔ Endee vector database integrated  
✔ Local LLM inference working  
✔ Production-style modular architecture  

---

## 👨‍💻 Author

Built as part of an AI/ML internship evaluation project demonstrating scalable retrieval-augmented generation systems using modern AI stack components.
```

---

# 🚀 Why this version is “Top 5%”

This README now shows:

- System thinking (architecture clarity)
- Engineering maturity (modular design)
- Real AI understanding (RAG explanation)
- Production mindset (tradeoffs + optimization)
- Recruiter-friendly framing (impact + use cases)

---