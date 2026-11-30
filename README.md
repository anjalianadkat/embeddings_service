# embeddings_service
A Python-based FastAPI service that generates text embeddings using Hugging Face's multilingual-e5-small model.

## Endpoints

This service exposes the following endpoints:

1. GET /embeddings
Accepts a query parameter named sentence and returns a JSON array of the embedding for a given sentence.

2. POST /embeddings/bulk
Accepts the JSON payload containing list of sentences and returns their embeddings in order.

3. POST /embeddings/similarity
Accepts a JSON payload containing two
sentences, sentence_1 and sentence_2 and returns the cosine similarity between their
embeddings.

4. POST /embeddings/search
Accepts a payload with query and a list of
sentences (passages, as required by the huggingface multilingual-e5-small-model) and returns the sentence that is most semantically similar to the query with its similarity score.

This model is loaded during application startup using FastAPI's lifespan capability.

## How to run the application locally?

Prerequisites:
- Python 3.12
- Huggingface Model

Clone the repository and navigate to the project root:

git clone https://github.com/anjalianadkat/embeddings_service.git
cd embeddings_service

Create and activate a virtual environment:

python3 -m venv .venv
source .venv/bin/activate

Install dependencies:

pip install -r requirements.txt

Navigate to the app directory and start the application:

cd app
uvicorn main:app --reload

Wait for the application to finish loading the model.

Once started, the application will be available at:

http://localhost:8000

The endpoints can be tested using the interactive Swagger UI:

http://localhost:8000/docs

Select an endpoint, click Try it out, enter the required parameters or JSON payload, and click Execute.

Running Tests Using pytest

From the project root, navigate to the app directory:

cd app
python -m pytest -v

This runs the tests located in app/tests/.

Make sure the project dependencies, including pytest, have been installed before running the tests.

## Docker: Build and Run Instructions

The Dockerfile contains the instructions to build a Docker image containing the FastAPI application and its Python dependencies.

Prerequisites:

Docker Desktop must be installed and running.

### Build the Docker Image

From the project root (where the Dockerfile is located), run:

docker build -t embeddings_service:latest .

The first build may take several minutes because it installs dependencies such as SentenceTransformers and PyTorch. Subsequent builds can reuse cached layers when dependencies haven't changed.

### Run the Docker Container

docker run --rm -p 8080:8080 embeddings_service:latest

This starts the FastAPI application inside the container and maps container port 8080 to port 8080 on the user's machine.

The following logs show when the application is ready to use:

Waiting for application startup.
Application startup complete.

The application can then be accessed at: http://localhost:8080

To test the endpoints using Swagger UI, open: http://localhost:8080/docs
Stop the container using Ctrl+C.

### Testing Endpoints Using curl

Use the following commands in a separate terminal while the Docker container is running.

1. GET /embeddings

curl -G "http://localhost:8080/embeddings" \
  --data-urlencode "sentence=quick brown fox"

Returns a JSON response containing embedding vector.

2. POST /embeddings/bulk

curl -X POST "http://localhost:8080/embeddings/bulk" \
  -H "Content-Type: application/json" \
  -d '{
    "sentences": [
      "the quick brown fox jumps over the lazy dog",
      "the five boxing wizards jump quickly"
    ]
  }'

Returns a list of embeddings corresponding to the input sentences.

3. POST /embeddings/similarity

curl -X POST "http://localhost:8080/embeddings/similarity" \
  -H "Content-Type: application/json" \
  -d '{
    "sentence_1": "the quick brown fox jumps over the lazy dog",
    "sentence_2": "the five boxing wizards jump quickly"
  }'

Returns the cosine similarity between the two sentences.

4. POST /embeddings/search

curl -X POST "http://localhost:8080/embeddings/search" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "pickled peppers",
    "sentences": [
      "the quick brown fox jumps over the lazy dog",
      "peter piper picked a peck of pickled peppers"
    ]
  }'

Returns the most semantically similar sentence and its similarity score.

### Testing Invalid Requests

For example, an empty sentence list can be tested using:

curl -i -X POST "http://localhost:8080/embeddings/bulk" \
  -H "Content-Type: application/json" \
  -d '{"sentences": []}'

If the request schema requires at least one sentence, FastAPI returns HTTP 422 with validation details.

## Documents Referenced

- Folder Structure: https://fastapi.tiangolo.com/tutorial/bigger-applications/#an-example-file-structure
- Model Usage: https://colab.research.google.com/notebook#scrollTo=a7WH_Mjv_UHJ&fileId=https%3A//huggingface.co/intfloat/multilingual-e5-small.ipynb
- Schema: https://fastapi.tiangolo.com/tutorial/response-model/
- Load model before request: https://fastapi.tiangolo.com/advanced/events/?h=lifespan#lifespan; https://starlette.dev/applications/
- Deploy using Docker: https://fastapi.tiangolo.com/deployment/docker/ 
- Similarity Calculation: https://sbert.net/docs/package_reference/sentence_transformer/model.html?com#sentence_transformers.SentenceTransformer.similarity
- Testing: https://stackoverflow.com/questions/66657678/performing-get-requests-with-parameter-in-pytest


### AI Assistance

ChatGPT to discuss concepts of FastAPI state, troubleshoot errors, reduce application size by updating .dockerignore, and improve documentation.

