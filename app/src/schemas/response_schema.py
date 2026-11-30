from pydantic import BaseModel


class EmbeddingsResponse(BaseModel):
    embeddings: list[list[float]]


class SimilarityResponse(BaseModel):
    similarity: float


class SearchResponse(BaseModel):
    top_result: str
    similarity: float