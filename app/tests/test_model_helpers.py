from sentence_transformers import SentenceTransformer
from app.src.model_helpers import preprocess_sentence, generate_bulk_embeddings, calculate_similarity
model = SentenceTransformer("intfloat/multilingual-e5-small")


def test_preprocess_sentence():
    result = preprocess_sentence(input_type="query", sentence="Hello world")
    assert "query" in result

def test_generate_embeddings():
    sentences = ["I am a cat", "Hello world"]
    embeddings = generate_bulk_embeddings(sentences=sentences, input_type="query", model=model)
    assert len(embeddings)== len(sentences)
