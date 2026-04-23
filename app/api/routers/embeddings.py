from fastapi import APIRouter

from app.schemas.schemas import RerankRequest, TextList
from app.services.embedding_service import embed_texts, rerank_texts

router = APIRouter()


@router.post("/embeddings")
async def embed(text_list: TextList):
    embeddings = await embed_texts(text_list.texts)
    embeddings = embeddings.tolist()
    return {"vectors": embeddings}


@router.post("/rerank")
async def rereank(rerank_request: RerankRequest):
    return {
        "reranked_texts": await rerank_texts(
            rerank_request.query, rerank_request.texts, rerank_request.limit
        )
    }
