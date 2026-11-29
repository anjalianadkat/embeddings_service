from fastapi import FastAPI, APIRouter, Request, Depends
from contextlib import asynccontextmanager
from sentence_transformers import SentenceTransformer
import numpy as np
from src.schemas.request_schema import (
    EmbeddingsRequest,
    SearchRequest,
    SimilarityRequest,
)
from src.schemas.response_schema import (
    EmbeddingsResponse,
    SearchResponse,
    SimilarityResponse,
)
from src.model_helpers import (
    preprocess_sentence,
    generate_bulk_embeddings,
    calculate_similarity,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.model = SentenceTransformer("intfloat/multilingual-e5-small")
    yield


# Dependency to retrieve the loaded model from app.state
def get_model(request: Request) -> SentenceTransformer:
    return request.app.state.model


app = FastAPI(lifespan=lifespan)
router = APIRouter(prefix="/embeddings")


@router.get("")
def get_embeddings(sentence: str, model: SentenceTransformer = Depends(get_model)):
    sentence = preprocess_sentence(sentence=sentence, input_type="query")
    embeddings = model.encode(sentence)
    return {"embedding": embeddings.tolist()}


@router.post("/bulk", response_model=EmbeddingsResponse)
def get_bulk_embeddings(
    payload: EmbeddingsRequest, model: SentenceTransformer = Depends(get_model)
):
    embeddings = generate_bulk_embeddings(
        sentences=payload.sentences, input_type="query", model=model
    )

    return EmbeddingsResponse(embeddings=embeddings.tolist())


@router.post("/similarity", response_model=SimilarityResponse)
def get_similarity_score(
    payload: SimilarityRequest, model: SentenceTransformer = Depends(get_model)
):
    embeddings = generate_bulk_embeddings(
        sentences=[payload.sentence_1, payload.sentence_2], model=model
    )

    score = calculate_similarity(
        embedding_1=embeddings[0], embedding_2=embeddings[1], model=model
    )
    response = score.item()

    return SimilarityResponse(similarity=response)


from sentence_transformers import util


@router.post("/search", response_model=SearchResponse)
def search_embeddings(
    payload: SearchRequest, model: SentenceTransformer = Depends(get_model)
):

    query = preprocess_sentence(sentence=payload.query, input_type="query")
    passages = [
        preprocess_sentence(sentence=sentence, input_type="passage")
        for sentence in payload.sentences
    ]

    query_embedding = model.encode(query)
    passage_embeddings = model.encode(passages)

    # https://sbert.net/docs/package_reference/sentence_transformer/model.html?utm_source=chatgpt.com#sentence_transformers.SentenceTransformer.similarity
    similarities = model.similarity(query_embedding, passage_embeddings)
    closest = similarities.argmax().item()

    return SearchResponse(
        top_result=payload.sentences[closest],
        similarity=float(similarities[0][closest]),
    )


app.include_router(router)
