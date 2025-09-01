from rank_bm25 import BM25Okapi
import numpy as np

class HybridSearchEngine:
    def __init__(self, index, chunks, embed_fn=None):
        self.index = index
        self.chunks = chunks
        self.embed_fn = embed_fn
        self.bm25 = BM25Okapi([chunk["text"].split() for chunk in chunks])

    def search(self, query, top_k=3, alpha=0.5):
        semantic_results = {}
        lexical_results = {}

        if self.index is not None and self.embed_fn is not None:
            q_vec = np.array(self.embed_fn([query])[0], dtype="float32").reshape(1, -1)
            D, I = self.index.search(q_vec, top_k)
            semantic_results = {
                i: float(D[0][rank]) 
                for rank, i in enumerate(I[0]) 
                if 0 <= i < len(self.chunks)
            }

            if semantic_results:
                max_sem = max(semantic_results.values())
                semantic_results = {i: s / (max_sem + 1e-8) for i, s in semantic_results.items()}

        tokenized_query = query.split()
        bm25_scores = self.bm25.get_scores(tokenized_query)
        top_bm25_idx = np.argsort(bm25_scores)[::-1][:top_k]
        lexical_results = {i: float(bm25_scores[i]) for i in top_bm25_idx}

        if lexical_results:
            max_lex = max(lexical_results.values())
            lexical_results = {i: s / (max_lex + 1e-8) for i, s in lexical_results.items()}

        combined = {}
        for i in set(list(semantic_results.keys()) + list(lexical_results.keys())):
            sem_score = semantic_results.get(i, 0)
            lex_score = lexical_results.get(i, 0)
            combined[i] = alpha * sem_score + (1 - alpha) * lex_score

        ranked = sorted(combined.items(), key=lambda x: x[1], reverse=True)
        top_results = [
            {
                "text": self.chunks[i]["text"],
                "source": self.chunks[i]["source"],
                "score": score
            }
            for i, score in ranked[:top_k]
        ]

        return top_results
