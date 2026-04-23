from typing import Optional

from app.schemas.schemas import RerankResult
from app.services.startup import load_models

bi_encoder, cross_encoder = load_models()


async def embed_texts(texts):
    return bi_encoder.encode(texts)


async def rerank_texts(query, texts, limit: Optional[int] = None):
    if limit is None:
        limit = len(texts)
    pairs = [[query, text] for text in texts]
    scores = cross_encoder.predict(pairs)
    results = [
        RerankResult(text=text, score=float(score), index=i)
        for i, (text, score) in enumerate(zip(texts, scores))
    ]
    sorted_results = sorted(results, key=lambda x: x.score, reverse=True)
    for rank, item in enumerate(sorted_results):
        item.rank = rank
    if limit < len(sorted_results):
        sorted_results = sorted_results[:limit]
    return sorted_results
