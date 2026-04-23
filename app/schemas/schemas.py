from typing import List, Optional

from pydantic import BaseModel


class TextList(BaseModel):
    texts: List[str]


class RerankRequest(BaseModel):
    query: str
    texts: List[str]
    limit: Optional[int] = None


class RerankResult(BaseModel):
    text: str
    score: float
    index: int
    rank: Optional[int] = None


class RerankResponse(BaseModel):
    reranked_results: List[RerankResult]
