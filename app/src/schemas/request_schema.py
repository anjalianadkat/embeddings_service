from pydantic import BaseModel, Field


class EmbeddingsRequest(BaseModel):
    sentences: list[str] = Field(min_length=1)


class SimilarityRequest(BaseModel):
    sentence_1: str
    sentence_2: str


class SearchRequest(BaseModel):
    query: str = Field(min_length=1)
    sentences: list[str] = Field(min_length=1)
