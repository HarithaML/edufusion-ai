# EduFusion – AI-Powered Educational Platform

EduFusion is a full-stack generative AI application designed to help students learn outside the classroom through PDF-based question answering and automated essay grading. The platform supports both students and teachers with separate dashboards and workflows.

---

## 🚀 Features

### 👩‍🎓 Student Mode
- Upload textbooks (PDF)
- Chat with the document using RAG (LangChain)
- Get instant answers, summaries, definitions
- Simple React-based chat UI

### 👩‍🏫 Teacher Mode
- Upload student essays
- Add custom rubric
- AI-powered scoring with detailed feedback
- Essay grading pipeline:
  - Chunk → Embed → LLM Evaluation

---

## 🧱 Architecture

### Frontend
- Built with React
- Student & Teacher dashboards
- PDF/Essay upload components
- Chat interface

### Backend (FastAPI)
- `/upload_pdf` – PDF handling  
- `/ask_pdf_question` – RAG Q&A  
- `/grade_essay` – Essay evaluation  
- Uses LangChain + LangGraph for pipelines  
- Llama3 (via ChatOllama or OpenAI)

### RAG Pipeline
1. Chunk PDF  
2. Create embeddings  
3. Store in vector DB  
4. Query + LLM generation  

### Essay Grading Pipeline
1. chunk_essay_node  
2. embed_essay_node  
3. generate_evaluation_node  

---

## ☁️ Deployment (AWS)
- EC2 → FastAPI backend  
- S3 → PDF & essay storage  
- CloudFront → React UI  
- IAM roles for secure access  

---

## 🛠️ Tech Stack
- **Frontend:** React, Tailwind  
- **Backend:** FastAPI, Python  
- **AI Engine:** LangChain, LangGraph, Llama3  
- **Deployment:** AWS EC2, S3  
- **Vector DB:** FAISS / Chroma  

---


