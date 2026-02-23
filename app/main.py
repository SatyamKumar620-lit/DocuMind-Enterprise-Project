from fastapi import FastAPI
from pydantic import BaseModel
from app.rag_chain import get_section_answer

# Create FastAPI app FIRST
app = FastAPI(title="DocuMind Enterprise API")


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def root():
    return {"message": "DocuMind Enterprise Running"}


@app.post("/ask")
def ask_question(request: QuestionRequest):

    answer, docs = get_section_answer(request.question)

    if not docs:
        return {
            "answer": "Section not found in document.",
            "sources": []
        }

    sources = []
    for doc in docs:
        sources.append({
        "source_document": doc.metadata.get("source_document"),
        "section": doc.metadata.get("section"),
        "page_number": doc.metadata.get("page_number")
    })


    return {
        "answer": answer,
        "sources": sources
    }
