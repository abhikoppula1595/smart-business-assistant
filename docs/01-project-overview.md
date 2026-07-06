# Smart Business Assistant (RAG Platform)

## Project Goal

The goal of this project is to build a Retrieval-Augmented Generation (RAG) chatbot that can answer questions using business-specific documents instead of relying only on the knowledge of a Large Language Model (LLM).

Unlike ChatGPT, which answers from its training knowledge, this chatbot first searches the company's documents and then generates an answer using only the relevant information.

This project is built completely with free and local tools.

---

## Problem Statement

Small businesses usually have information stored in:

- Menus
- FAQ documents
- Company policies
- Business hours
- Product catalogs
- Internal documents

Customers repeatedly ask the same questions.

Examples:

- What are your business hours?
- Do you have vegetarian options?
- What is today's special?
- How much does a Cheese Burger cost?

Instead of employees answering these questions repeatedly, an AI assistant can answer automatically.

---

## Current Architecture

User
↓
FastAPI API
↓
Sentence Transformer
(Create Question Embedding)
↓
FAISS Vector Search
↓
Retrieve Relevant Chunks
↓
Ollama (Qwen2.5)
↓
Generate Final Answer
↓
Return Response

---

## Technologies Used

- Python
- FastAPI
- Uvicorn
- Ollama
- Qwen2.5
- Sentence Transformers
- FAISS
- LangChain Text Splitters

---

## Current Features

✔ Local AI Model

✔ FastAPI Backend

✔ Restaurant Knowledge Base

✔ Document Chunking

✔ Embedding Generation

✔ Vector Search using FAISS

✔ RAG-based Question Answering

---

## Current Limitations

Currently the application:

- Supports one business.
- Reads one text document.
- Uses a local FAISS index.
- Has no web interface.
- Has no authentication.

These features will be added in future versions.

---

## Future Improvements

- Support multiple businesses
- Upload PDF, DOCX and TXT files
- Automatic knowledge base creation
- Chat interface
- Admin dashboard
- Docker support
- Kubernetes deployment
- Cloud deployment