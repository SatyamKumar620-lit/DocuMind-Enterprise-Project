<<<<<<< HEAD
 🚀 DocuMind Enterprise:-

🧠 **A Structured RAG-Based Document Intelligence Microservice Built with FastAPI, HuggingFace Embeddings, and Qdrant Vector Database**

📌 Project Overview :-

DocuMind Enterprise is a modular Retrieval-Augmented Generation (RAG) backend system designed to:

1. 📄 Parse structured PDF documents
2. 🧩 Extract meaningful sections
3. 🔎 Perform semantic search
4. 📚 Provide citation-supported answers
5. 🌐 Expose functionality through a REST API
This system is built with a production-oriented architecture suitable for scalable backend services.

🏗 System Architecture :-

The system follows a layered architecture:
1️⃣ Ingestion Layer
2️⃣ Embedding Layer
3️⃣ Vector Storage Layer (Qdrant)
4️⃣ Retrieval Layer
5️⃣ FastAPI API Layer
This separation ensures modularity, maintainability, and scalability.

📂 Project Structure :-
DocuMind_Enterprise_Project/
│
├── app/
│   ├── main.py              # FastAPI application
│   ├── ingest.py            # Document ingestion pipeline
│   ├── rag_chain.py         # Retrieval & response logic
│   ├── config.py            # Configuration variables
│
├── data/
│   └── pdfs/                # Input PDF documents
│
├── qdrant_data/             # Local vector storage
│
├── requirements.txt
└── README.md

✨ Key Features :- 

📥 1️⃣ Section-Aware Ingestion
🧠 2️⃣ Transformer-Based Embeddings
🗄 3️⃣ Qdrant Vector Database Integration
🔎 4️⃣ Advanced Retrieval System
📚 5️⃣ Citation-Enabled Responses.

📥 Ingest Documents:-

1.Place PDF files inside:
👉data/pdfs/
then,

2.Run ingestion in terminal :-
⭐python -m app.ingest

You will get output like this 👇
   Starting ingestion pipeline...
   Total sections stored: 5
   Old Qdrant storage deleted.
   Ingestion completed successfully.
It means your imgestion pipeline is working correctly and completed successfully.


🌐 Run the API Server:-
  👉uvicorn app.main:app --reload

Access Swagger UI at:
http://127.0.0.1:8000/docs


🔎 Sample API Usage
POST /ask

Example request:

curl -X POST "http://127.0.0.1:8000/ask" \
-H "Content-Type: application/json" \
-d '{"question": "Tell me about projects"}'

Example response:

{
  "answer": "...",
  "sources": [
    {
      "source_document": "resume.pdf",
      "section": "projects",
      "page_number": 2
    }
  ]
}

🛠 Tech Stack :-
1. Python
2. FastAPI
3. HuggingFace Embeddings
4. Qdrant Vector Database
5. LangChain
=======
# DocuMind-Enterprise-Project
>>>>>>> 576e06599ccd093f5faa0f127f3d1fcb67617c8c
