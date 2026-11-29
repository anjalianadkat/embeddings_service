from fastapi import Request
from fastapi.testclient import TestClient
from sentence_transformers import SentenceTransformer
from main import get_embeddings, get_bulk_embeddings, get_similarity_score
from main import app
import pytest

client = TestClient(app)


def get_model(request: Request) -> SentenceTransformer:
    return request.app.state.model


def test_get_endpoint():
    with TestClient(app) as client:
        # https://stackoverflow.com/questions/66657678/performing-get-requests-with-parameter-in-pytest
        response = client.get("/embeddings?sentence=the quick brown fox")
    assert response.status_code == 200


# https://fastapi.tiangolo.com/advanced/testing-events/?utm_source=chatgpt.com
def test_get_bulk_embeddings():
    with TestClient(app) as client:
        # Inside the "with TestClient" block, the lifespan starts and items added
        response = client.post(
            "/embeddings/bulk",
            json={
                "sentences": [
                    "the quick brown fox jumps over the laxy dog",
                    "the five boxing wizards jump quickly",
                ]
            },
        )
    assert response.status_code == 200
    embeddings = response.json()["embeddings"]
    assert len(embeddings) == 2
    assert len(embeddings[0]) == 384
    assert len(embeddings[1]) == 384


def test_get_similarity_score():
    with TestClient(app) as client:
        response = client.post(
            "/embeddings/similarity",
            json={
                "sentence_1": "the quick brown fox jumps over the lazy dog",
                "sentence_2": "the five boxing wizards jump quickly",
            },
        )

    assert response.status_code == 200
    result = response.json()

    assert "similarity" in result
    assert result["similarity"] == 0.836848258972168


def test_get_similarity_score2():
    with TestClient(app) as client:
        response = client.post(
            "/embeddings/similarity",
            json={
                "sentence_1": "the quick brown fox jumps over the lazy dog",
                "sentence_2": "the quick brown fox jumps over the lazy dog",
            },
        )

    assert response.status_code == 200
    result = response.json()

    assert "similarity" in result
    assert result["similarity"] == 1


def test_search_embeddings():
    with TestClient(app) as client:
        response = client.post(
            "/embeddings/search",
            json={
                "query": "pickled peppers",
                "sentences": [
                    "the quick brown fox jumps over the lazy dog",
                    "peter piper picked a peck of pickled peppers",
                ],
            },
        )
    assert response.status_code == 200

    result = response.json()
    assert "top_result" in result
    assert result["top_result"] == "peter piper picked a peck of pickled peppers"
    assert result["similarity"] == 0.8962816596031189


# def test_search_embeddings_2():
#     with TestClient(app) as client:
#         response = client.post(
#             "/embeddings/search",
#             json={
#                 "query": "pickled peppers",
#                 "sentences": [
#                     "pickled peppers",
#                     "",
#                 ],
#             },
#         )
#     assert response.status_code == 200

#     result = response.json()
#     assert "top_result" in result
#     assert result["top_result"] == "pickled peppers"
#     assert result["similarity"] == 1.0
