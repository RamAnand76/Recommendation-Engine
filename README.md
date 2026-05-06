# Freelance Platform Recommendation Engine

A production-grade, scalable recommendation and search system designed for freelance platforms (like Fiverr or Upwork). This system prioritizes **Relevance**, **Fairness**, and **Data Sovereignty** by using a 100% open-source stack.

## 🏗️ High-Level Architecture

The system follows a modular **5-Stage Recommendation Pipeline**:

1.  **Candidate Selection**: Filters thousands of gigs down to 100-200 relevant candidates using SEO (Search) or Trending/Similarity (Suggestions).
2.  **Feature Extraction**: Fetches real-time metrics from the **3 Pillars** (SEO, Engagement, Freelancer Quality).
3.  **Ranking Engine**: Applies a weighted scoring algorithm to normalize and rank candidates.
4.  **Result Mixer**: Implements business logic (Boosted Gigs) and fairness (New Freelancer Boost) using a slot-based mixing strategy.
5.  **Feedback Loop**: Captures implicit signals (clicks, dwell time, saves) to update the ranking features in real-time.

---

## 🧠 The 3 Pillars of Ranking

### Pillar 1: SEO (Reactive Precision)
*   **Weights**: Title (3.0) > Tags (2.0) > Description (1.0).
*   **Logic**: Multi-field keyword matching with weighted relevance scoring.

### Pillar 2: CTR & Engagement (Implicit Feedback)
*   **Metrics**: Click-through Rate (CTR), Dwell Time (ms), Skip Rate, Carousel Interactions, and "Save for Later" signals.
*   **Purpose**: Learns global "interest" levels to promote services that clients find most valuable.

### Pillar 3: Freelancer Factors (Marketplace Health)
*   **Metrics**: Rating, Response Time, Delivery Speed, Cancellation Rate, and Current Workload (Pending Jobs).
*   **Fairness**: Incorporates an "Exploration Budget" that gives new freelancers a 1-week artificial boost to gain their first reviews.

---

## 🛠️ Technical Stack

*   **Backend**: FastAPI (Python 3.10+) - Asynchronous, high-performance API.
*   **Database**: PostgreSQL / SQLite - Relational metadata storage.
*   **Search**: OpenSearch / Elasticsearch - Keyword and semantic retrieval.
*   **Cache**: Redis - Real-time engagement counters and session state.
*   **ORMs**: SQLAlchemy - Clean database abstraction.

---

## 🚀 Getting Started

1.  **Install Dependencies**:
    ```bash
    pip install -r backend/requirements.txt
    ```
2.  **Seed the Database**:
    ```bash
    python -m backend.app.seed
    ```
3.  **Run the Server**:
    ```bash
    python -m uvicorn backend.app.main:app --host 0.0.0.0 --port 8000
    ```
4.  **Run the Simulation**:
    ```bash
    python simulate_interactions.py
    ```

---

## 📈 Roadmap
- [x] Proactive Suggestion Funnel (MVP)
- [x] 3-Pillar Scoring Logic
- [ ] Full Search Funnel (Stage 3 Integration)
- [ ] OpenSearch/Vector Search Integration
- [ ] Personalized Two-Tower Neural Ranking
