# README.md

# IntraIntel

IntraIntel is a Retrieval-Augmented Generation (RAG) system designed to query user-uploaded documents efficiently using a hybrid search engine. It combines semantic search (via embeddings + FAISS) with lexical search (BM25), ensuring accurate retrieval of relevant information, and then leverages an LLM to generate grounded answers.

## Architecture Overview

- **Frontend (React + MUI)**:
  - Provides a chat interface for asking questions.
  - Displays uploaded documents in a list.

- **Backend (FastAPI)**:
  - Splits documents into manageable chunks.
  - Generates embeddings using *text-embedding-3-small*.
  - On queries, retrieves top-k chunks and augments them into the LLM prompt.
  - Calls *gpt-4o-mini* for generation of final responses.

- **Retrieval-Augmented Generation (RAG)**:
  - Retrieval: Hybrid (BM25 + FAISS) fetches the most relevant chunks.
  - Augmentation: Retrieved text is injected into the LLM prompt.
  - Generation: LLM produces an answer grounded in the retrieved context.

## Technologies Used

- FAISS (vector search)
- BM25 (lexical serach via *rank_bm25*)
- OpenAI *text-embedding-3-small* (for embeddings)
- OpenAI *gpt-4o-mini* (for generation)
- FastAPI
- Python
- Javascript
- React
- Axios

## How to Use

### 1. Start the Backend
- cd backend
- uvicorn main:app --reload

### 2. Start the Frontend
- cd Frontend
- npm install
- npm start

### 3. Upload documents
- Use the UI to upload .txt/.pdf/.md files.
- Documents will be split into chunks, embedded and indexed.

### 4. Ask Questions
- Type a question in the chat window.
- The system retrieves the most relevant chunks and generates an answer using the LLM.

## Example Query Flow
    1. Upload document.txt
    2. Ask: "What are the main findings in this document?"
    3. Backend: 
        - Retrieves top-k chunks via FAISS + BM25.
        - Augments LLM prompt with retrieved context.
        - Calls gpt-4o-mini to generate answer.
    4. Response is displayed in the chat window.

## Authors

- [@Jeel13](https://github.com/Jeel13)