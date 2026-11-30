from typing import Literal

from sentence_transformers import SentenceTransformer


# Preprocessing input for 1 sentence or multiple sentences
def preprocess_sentence(sentence: str, input_type: Literal["query", "passage"] = "query")->str:
    if input_type == "query":
        input = f"query: {sentence}"
    else:
            input = f"passage: {sentence}"
    return input


# Generate embeddings for a multiple sentences
def generate_bulk_embeddings(model: SentenceTransformer, sentences: list[str], input_type: Literal["query", "passage"] = "query"):
    updated_sentences = [
        preprocess_sentence(sentence=sentence, input_type=input_type)
        for sentence in sentences
    ]
    return model.encode(updated_sentences)


# Compute similarity score given 2 vector embeddings
def calculate_similarity(model: SentenceTransformer, embedding_1, embedding_2):
    return model.similarity(embedding_1, embedding_2)