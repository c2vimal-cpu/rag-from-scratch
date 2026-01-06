# 📚 Retrieval-Augmented Generation (RAG) System — CSIR NET Example

This project implements a **clean, modular Retrieval-Augmented Generation (RAG) system** from scratch using Python.

The system answers user questions **strictly based on provided documents**, ensuring grounded and reliable responses.

---

## 🔍 What This Project Does

- Loads domain-specific documents (CSIR NET exam details)
- Splits documents into manageable chunks
- Converts text into vector embeddings
- Stores embeddings in a FAISS vector database
- Retrieves the most relevant chunks for a query
- Uses an LLM to generate answers **only from retrieved context**
- Displays answers along with their source documents

---

## 🧠 Why Retrieval-Augmented Generation?

Large Language Models can hallucinate when answering from memory alone.

RAG solves this by:
1. **Retrieving relevant context** from a trusted knowledge base
2. **Generating answers** grounded strictly in that context

This project demonstrates a **production-style RAG pipeline**, not a demo notebook.

---

## 🏗️ Project Architecture


---

## 🔄 RAG Pipeline Flow

1. **Ingestion** → Load text documents
2. **Chunking** → Split documents into overlapping chunks
3. **Embedding** → Convert chunks into vectors
4. **Indexing** → Store vectors in FAISS
5. **Retrieval** → Fetch top-k relevant chunks
6. **Generation** → Generate answer from retrieved context

---

## ▶️ How to Run the Project

### 1. Clone the repository
```bash
git clone <repo-url>
cd rag-csir-net
