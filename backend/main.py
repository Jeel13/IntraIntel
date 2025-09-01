from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from openai import OpenAI
from dotenv import load_dotenv
from rank_bm25 import BM25Okapi

import faiss
import numpy as np
import os

from utils.persistence import save_index, load_index, reset_index
from utils.doc_ingestion import extract_text_from_pdf, extract_text_from_txt, extract_text_from_md
from utils.chunking import chunk_text
from utils.query_engine import HybridSearchEngine

load_dotenv()
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

print("Starting IntraIntel Backend...")

dimension = 1536
index, stored_chunks = load_index(dimension)

client = OpenAI()
openai_embeddings = client.embeddings

def embed_texts(texts):
    embeddings = []
    for t in texts:
        response = openai_embeddings.create(
            input=t,
            model="text-embedding-3-small"
        )
        embeddings.append(response.data[0].embedding)
    return embeddings

hybrid_engine = HybridSearchEngine(
    index=index,
    chunks=stored_chunks,
    embed_fn=embed_texts
)


@app.get("/")
def root():
    return {"message": "IntraIntel Backend is running."}


@app.get("/list_docs")
async def list_docs():
    documents = []
    for chunk in stored_chunks:
        filename = chunk["source"]["filename"]
        if filename not in documents:
            documents.append(filename)
    return {"documents": documents}


@app.post("/upload_doc")
async def upload_doc(file: UploadFile = File(...)):
    ext = file.filename.split(".")[-1].lower()

    if ext == "pdf":
        text = extract_text_from_pdf(file.file)
    elif ext == "txt":
        text = extract_text_from_txt(file.file)
    elif ext == "md":
        text = extract_text_from_md(file.file)
    else:
        return {"error": "Unsupported file type."}

    chunks = chunk_text(text)
    for i, chunk in enumerate(chunks):
        response = openai_embeddings.create(
            input=chunk,
            model="text-embedding-3-small"
        )

        embedding = response.data[0].embedding
        vector = np.array(embedding, dtype="float32")
        index.add(vector.reshape(1, -1))

        stored_chunks.append({
            "text": chunk,
            "source": {
                "filename": file.filename,
                "page": i + 1
            }
        })

    save_index(index, stored_chunks)

    hybrid_engine.chunks = stored_chunks
    hybrid_engine.bm25 = BM25Okapi([chunk["text"].split() for chunk in stored_chunks])

    return {
        "status": "success",
        "filename": file.filename,
        "chunks_added": len(chunks)
    }


@app.post("/ask")
async def ask(
    question: str = Form(...),
    document: str = Form(None)
):
    if document:
        filtered_chunks = [chunk for chunk in stored_chunks if chunk["source"]["filename"] == document]
        if not filtered_chunks:
            return {"answer": f"No chunks found for document {document}", "chunks_used": []}
        temp_engine = HybridSearchEngine(index=None, chunks=filtered_chunks)
        results = temp_engine.search(question, top_k=3, alpha=0.5)
    else:
        results = hybrid_engine.search(question, top_k=3, alpha=0.5)

    answer_context = " ".join([result["text"] for result in results])

    chat_response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful assistant. Only answer using the provided context. If the answer is not in context, say 'I don’t know.'"},
            {"role": "user", "content": f"Question: {question}\n\nContext:\n{answer_context}"}
        ]
    )

    answer = chat_response.choices[0].message.content

    return {
        "question": question,
        "answer": answer,
        "chunks_used": results,
        "document": document or "all"
    }


@app.post("/reset")
async def reset():
    global index, stored_chunks, hybrid_engine
    index, stored_chunks = reset_index(dimension)

    hybrid_engine = HybridSearchEngine(
        index=index,
        chunks=stored_chunks,
        embed_fn=embed_texts
    )

    return {"status": "reset successful"}


@app.get("/status")
def status():
    return {"num_chunks": len(stored_chunks), "index_size": index.ntotal}