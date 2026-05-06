# Freelance Platform Recommendation System

This is a production-ready boilerplate for a search and recommendation system, designed to handle the core challenges of relevance, fairness, and low latency.

## Architecture
The system follows a 5-stage pipeline:
1.  **Candidate Retrieval**: Keyword matching using Elasticsearch.
2.  **Feature Extraction**: Fetching freelancer metrics (rating, response time) and gig metrics (CTR).
3.  **Ranking**: Heuristic-based weighted scoring (can be evolved to ML).
4.  **Mixer**: Injecting business logic (Boosted gigs) and fairness (New freelancer boost).
5.  **Feedback Loop**: API for logging interactions to update metrics.

## Tech Stack
-   **FastAPI**: High-performance backend.
-   **PostgreSQL**: Metadata storage.
-   **Elasticsearch**: Fast search and retrieval.
-   **Redis**: Real-time feature storage (Metrics).
-   **Docker**: Orchestration.

## How to Run

1.  **Build and Start Services**:
    ```bash
    docker-compose up --build
    ```

2.  **Seed the Database**:
    Once the containers are running, run the seeding script:
    ```bash
    docker-compose exec backend python -m app.seed
    ```

3.  **Test the Search API**:
    Open your browser or Postman and go to:
    `http://localhost:8000/search?q=Web Design`

## Project Structure
-   `backend/app/main.py`: Entry point and pipeline orchestration.
-   `backend/app/services/search_service.py`: Retrieval logic.
-   `backend/app/services/ranking_service.py`: Scoring logic.
-   `backend/app/services/mixer_service.py`: Fairness & Boosting logic.
-   `backend/app/models/models.py`: Database schema.
