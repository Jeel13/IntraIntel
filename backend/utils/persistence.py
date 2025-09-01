import faiss
import os
import json

DATA_DIR=os.path.join(os.path.dirname(__file__), "..", "data")
INDEX_FILE=os.path.join(DATA_DIR, "index.faiss")
CHUNKS_FILE=os.path.join(DATA_DIR, "chunks.json")

def save_index(index, chunks):
    os.makedirs(DATA_DIR, exist_ok=True)
    try:
        faiss.write_index(index, INDEX_FILE)
        with open(CHUNKS_FILE, "w", encoding="utf-8") as f:
            json.dump(chunks, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"Error saving index or chunks: {e}")

def load_index(dimension):
    if os.path.exists(INDEX_FILE) and os.path.exists(CHUNKS_FILE):
        try:
            index = faiss.read_index(INDEX_FILE)
            with open(CHUNKS_FILE, "r", encoding="utf-8") as f:
                chunks = json.load(f)
            return index, chunks
        except Exception as e:
            print(f"Error loading index or chunks: {e}")

    return faiss.IndexFlatL2(dimension), []

def reset_index(dimension):
    if os.path.exists(INDEX_FILE):
        os.remove(INDEX_FILE)
    if os.path.exists(CHUNKS_FILE):
        os.remove(CHUNKS_FILE)
    return faiss.IndexFlatL2(dimension), []