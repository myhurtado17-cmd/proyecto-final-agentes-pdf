from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os

from app.pdf_utils import load_pdf, chunk_text
from app.rag import create_embeddings, search, ask_llm, detect_intent

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "data"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    filename = os.path.basename(file.filename or "uploaded.pdf")
    file_path = os.path.join(UPLOAD_DIR, filename)

    with open(file_path, "wb") as f:
        f.write(await file.read())

    text = load_pdf(file_path)
    chunks = chunk_text(text)

    create_embeddings(chunks)

    return {
        "message": "PDF cargado y analizado correctamente"
    }


class QuestionRequest(BaseModel):
    question: str


@app.post("/ask")
async def ask_question(request: QuestionRequest):
    intent = detect_intent(request.question)
    context = search(request.question, intent=intent)
    answer = ask_llm(request.question, context, intent=intent)

    return {
        "question": request.question,
        "intent": intent,
        "answer": answer
    }