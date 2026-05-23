# 📄 RAG-Based PDF Question Answering System

<p align="center">
<img src="https://img.shields.io/badge/Python-3.11-blue?logo=python">
<img src="https://img.shields.io/badge/FastAPI-Backend-green?logo=fastapi">
<img src="https://img.shields.io/badge/Streamlit-Frontend-red?logo=streamlit">
<img src="https://img.shields.io/badge/LangChain-RAG-blueviolet">
<img src="https://img.shields.io/badge/FAISS-VectorDB-orange">
<img src="https://img.shields.io/badge/Groq-LLM-black">
<img src="https://img.shields.io/badge/Status-Completed-brightgreen">
<img src="https://img.shields.io/badge/License-MIT-green">
</p>

<p align="center">
  <img src="https://readme-typing-svg.herokuapp.com?size=22&duration=3000&color=36BCF7&center=true&vCenter=true&width=700&lines=AI-Powered+PDF+Question+Answering;Retrieval-Augmented+Generation+(RAG);FastAPI+%2B+Streamlit+Architecture;FAISS+Vector+Search+%2B+LLM;Hallucination-Protected+Responses" />
</p>

---

An AI-powered **RAG-Based PDF Question Answering System** built using **FastAPI, Streamlit, LangChain, FAISS, HuggingFace Embeddings, Groq LLM, and SQLite**.
# 📄 RAG-Based PDF Question Answering System

An AI-powered **RAG-Based PDF Question Answering System** built using **FastAPI, Streamlit, LangChain, FAISS, HuggingFace Embeddings, Groq LLM, and SQLite**.

This application allows users to upload PDF documents and ask natural language questions based strictly on the uploaded content using **Retrieval-Augmented Generation (RAG)**.

---

# 🚀 Features

- PDF Upload & Processing
- Retrieval-Augmented Generation (RAG)
- Intelligent Question Answering
- Hallucination Prevention
- Duplicate Question Detection
- Chat History Memory
- FastAPI Backend
- Streamlit Frontend

---

# 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core Programming |
| FastAPI | Backend API |
| Streamlit | Frontend UI |
| LangChain | RAG Pipeline |
| FAISS | Vector Database |
| HuggingFace | Embeddings |
| Groq API | LLM Inference |
| SQLite | Chat History |

---

# 📂 Project Structure

```text
project/
│
├── app.py
├── streamlit_app.py
├── chat_memory.py
├── requirements.txt
├── faiss_index/
├── chat_history.db
└── README.md
```

---

# ⚙️ Installation Guide

## 1️⃣ Clone Repository

```bash
git clone https://github.com/likith-y/RAG.git
cd pdf-rag-chatbot
```

---

## 2️⃣ Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux/Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables( API KEY)

Create a API key and past in code line 19:

```env
GROQ_API_KEY=your_groq_api_key
```

---

# ▶️ Running the Application

## Start FastAPI Server
Terminal 1 - Backend:
```bash
python -m uvicorn app:api --reload
```

FastAPI URL:

```text
http://127.0.0.1:8000
```

---

## Run Streamlit Frontend
Terminal 2 - frontend:
```bash
python -m streamlit run streamlit_app.py
```

Streamlit URL:

```text
http://localhost:8501 
```

---

# 📤 API Endpoints

## Upload PDF

```http
POST /upload
```

Uploads and processes PDF documents.

---

## Ask Questions

```http
POST /query
```

### Request Body

```json
{
    "question": "What is Neural Network?"
}
```

### Response

```json
{
    "question": "What is Neural Network?",
    "answer": " Neural Network is...",
    "retrieval_time_sec": 0.42,
    "llm_response_time_sec": 1.12
}
```
### 📸 Screenshots
## Uploaded PDF Interface

![Uploaded UI](uploaded.png)

---
## Question Answering Interface

![Query1](query1.png)

---
## Hallucination Protection Interface

![Hallucination Protection](Hallucination.png)

---
## Swagger API Documentation

![Swagger API](swagger.png)

---
# 🔍 RAG Pipeline Workflow

```text
┌─────────────────────────────────────────────────────────────┐
│                      PDF UPLOAD FLOW                         │
├─────────────────────────────────────────────────────────────┤
│  User Uploads PDF                                            │
│         ↓                                                    │
│  PyPDFLoader Extracts Text                                   │
│         ↓                                                    │
│  RecursiveCharacterTextSplitter Creates Chunks (700 chars)  │
│         ↓                                                    │
│  HuggingFace Embeddings Generate Vectors                     │
│         ↓                                                    │
│  FAISS Stores Vectors Locally                                │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                      QUERY FLOW                              │
├─────────────────────────────────────────────────────────────┤
│  User Asks Question                                          │
│         ↓                                                    │
│  Question Normalized (lowercase, stripped)                   │
│         ↓                                                    │
│  Duplicate Detection (checks last question)                  │
│         ↓                                                    │
│  Similarity Search in FAISS (k=3 or k=6 for summaries)      │
│         ↓                                                    │
│  Dynamic Score Filtering (best_score + 0.6 threshold)       │
│         ↓                                                    │
│  Context Built from Relevant Chunks                          │
│         ↓                                                    │
│  Chat History Added (last 5 Q&A pairs)                       │
│         ↓                                                    │
│  Groq LLM Generates Answer (strictly from context)           │
│         ↓                                                    │
│  Response Validated & Saved to SQLite                        │
│         ↓                                                    │
│  Final Response Displayed in Streamlit                       │
└─────────────────────────────────────────────────────────────┘
```

---

# 💾 Database

```sql
CREATE TABLE chats (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    question TEXT,
    answer TEXT
)
```

---

# 🛡️ Hallucination Protection

- Restricts answers strictly to PDF context
- Prevents unsupported AI-generated information
- Returns:
  `Information not found in PDF.`
  when no relevant context exists

---

# ⚡ Performance Optimizations

- FAISS vector indexing
- Fast embedding model
- Dynamic chunk filtering
- Duplicate question prevention
- Context optimization

---

# 🔥 Future Improvements

- Multi-PDF support
- OCR support
- Persistent vector database
- Docker deployment
- User authentication



# 🧪 Testing

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

---

# 👨‍💻 Author

**Yerramsetty Likith**  

Computer Science Engineering (AI & ML) Student  

<h2 align="center">📬 Contact</h2>

<p align="center">
<a href="mailto:likithyerramsetty@gmail.com">
<img src="https://img.shields.io/badge/Email-likithyerramsetty%40gmail.com-red?style=for-the-badge&logo=gmail">
</a>
</p>

##
Focused on:
- Artificial Intelligence
- Machine Learning
- NLP
- FastAPI Applications
- RAG Systems


# ⭐ Conclusion

The PDF RAG Chatbot demonstrates how Retrieval-Augmented Generation (RAG) can be combined with vector databases and Large Language Models (LLMs) to create intelligent document-based AI systems.  

The project incorporates advanced features such as semantic search, hallucination prevention, duplicate question detection, dynamic context retrieval, and chat history memory to improve answer accuracy and conversational continuity.  

By integrating FastAPI, Streamlit, FAISS, HuggingFace Embeddings, and Groq LLM, the system delivers an efficient, scalable, and context-aware PDF Question Answering solution.
