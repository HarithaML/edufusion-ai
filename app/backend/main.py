import json
import os

from core.essay_grading_system.essay_grading_pipeline import run_essay_grading_pipeline
from core.Rag.rag_pipeline import run_rag_pipeline
from fastapi import FastAPI, File, Form, UploadFile
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow requests from React dev server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "uploaded_pdfs"
os.makedirs(UPLOAD_DIR, exist_ok=True)


# --- RAG Chat endpoint ---
@app.post("/api/rag-chat")
async def rag_chat(file: UploadFile = File(...), query: str = Form(...)):
    # Save PDF temporarily
    filename = file.filename or "uploaded_file.pdf"
    file_path = os.path.join(UPLOAD_DIR, filename)
    with open(file_path, "wb") as f:
        f.write(await file.read())

    # Run RAG pipeline
    result = run_rag_pipeline(file_path, query)
    return result


# --- Essay Grading endpoint ---
@app.post("/api/grade-essay")
async def grade_essay(file: UploadFile = File(...)):
    # Save PDF temporarily
    filename = file.filename or "uploaded_file.pdf"
    file_path = os.path.join(UPLOAD_DIR, filename)
    with open(file_path, "wb") as f:
        f.write(await file.read())

    evaluation = run_essay_grading_pipeline(file_path)
    return {"evaluation": evaluation, "filename": filename}
