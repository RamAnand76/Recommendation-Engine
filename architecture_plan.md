# Recommendation System Architecture Design

This document outlines the architecture, tech stack, and roadmap for a production-grade recommendation/search system for a freelance platform.

## 1. Architecture Validation & Refinements

The proposed 5-stage funnel is industry-standard. However, to reach production-grade performance and reliability, we should refine the components:

### A. Search Funnel (Reactive) — Full Detail

> Triggered when a logged-in client submits a search query.

```mermaid
graph TD
    %% ── INPUTS ──────────────────────────────────────────────────────────────
    I1["🔤 Search Query (Text)"]
    I2["📁 Gig Title / Description / Tags (OpenSearch Index)"]
    I3["📊 Historical CTR Counters (Redis)"]
    I4["⏱️ Dwell Time per Gig (Kafka Event Log)"]
    I5["💾 Save / Find-Later Count (PostgreSQL)"]
    I6["🚫 Skip Rate (Kafka Event Log)"]
    I7["🖼️ Carousel Interaction Rate (Kafka Event Log)"]
    I8["⭐ Freelancer Rating & Reviews (PostgreSQL)"]
    I9["🚀 Response Time & Delivery Speed (PostgreSQL)"]
    I10["❌ Cancellation Rate & Reports (PostgreSQL)"]
    I11["📦 Active Workload - Pending Jobs (PostgreSQL)"]
    I12["💰 Boosted Gig Flag (PostgreSQL)"]
    I13["🆕 New Freelancer Flag + Join Date (PostgreSQL)"]

    %% ── PILLAR 1: SEO ───────────────────────────────────────────────────────
    I1 & I2 --> P1["🔍 PILLAR 1 — SEO Score\n\nTitle Match Weight ×3\nDescription Keyword Density\nTags / Fuzzy Match\n\nTool: OpenSearch BM25"]

    %% ── PILLAR 2: CTR & ENGAGEMENT ──────────────────────────────────────────
    I3 & I4 & I5 & I6 & I7 --> P2["📈 PILLAR 2 — CTR & Engagement Score\n\nCTR = Clicks ÷ Impressions\nDwell Time Score\nSave Signal Boost\nSkip Penalty\nCarousel Interaction Bonus\n\nTool: Redis + Kafka"]

    %% ── PILLAR 3: FREELANCER FACTORS ────────────────────────────────────────
    I8 & I9 & I10 & I11 --> P3["🧑‍💼 PILLAR 3 — Freelancer Quality Score\n\nRating Weight\nResponse Time Score\nDelivery Speed Score\nCancellation Penalty\nReport Penalty\nWorkload Penalty\n\nTool: PostgreSQL"]

    %% ── RANKING ENGINE ──────────────────────────────────────────────────────
    P1 & P2 & P3 --> R["⚖️ RANKING ENGINE\n\nFinal Score =\n(SEO × 0.4) +\n(CTR × 0.3) +\n(Freelancer × 0.3)\n\nTop 20 Candidates Selected"]

    %% ── MIXER ───────────────────────────────────────────────────────────────
    I12 & I13 --> M
    R --> M["🎛️ MIXER — Business Logic\n\nSlot 1-2 → Boosted Gigs (if relevant)\nSlot 3-4 → New Freelancer Boost (1-week)\nSlot 5-20 → Highest Ranked Organic Gigs"]

    %% ── OUTPUT ──────────────────────────────────────────────────────────────
    M --> O["✅ FINAL OUTPUT\n20 Mixed Results\nto Client UI"]
```

---

### B. Suggestion Funnel (Proactive) — Full Detail

> Triggered when a logged-in client lands on the Home Page or views a specific Gig.

```mermaid
graph TD
    %% ── INPUTS ──────────────────────────────────────────────────────────────
    C1["📍 Trigger Context\nHome Page / Gig Page / Category Page"]
    C2["🌡️ Global Trending Gigs\nHigh Velocity: Clicks per Hour (Redis)"]
    C3["🔗 Item Similarity Vectors\nGig Embeddings in Qdrant"]
    C4["📊 Historical CTR Counters (Redis)"]
    C5["⏱️ Dwell Time per Gig (Kafka Event Log)"]
    C6["💾 Save / Find-Later Count (PostgreSQL)"]
    C7["🚫 Skip Rate (Kafka Event Log)"]
    C8["⭐ Freelancer Rating & Reviews (PostgreSQL)"]
    C9["🚀 Response Time & Delivery Speed (PostgreSQL)"]
    C10["❌ Cancellation Rate & Reports (PostgreSQL)"]
    C11["📦 Active Workload - Pending Jobs (PostgreSQL)"]
    C12["💰 Boosted Gig Flag (PostgreSQL)"]
    C13["🆕 New Freelancer Flag + Join Date (PostgreSQL)"]

    %% ── CANDIDATE SELECTION ─────────────────────────────────────────────────
    C1 & C2 & C3 --> CS["🎯 CANDIDATE SELECTION\n\nHome Page → Top Trending + Diverse Categories\nGig Page → Nearest Neighbour Vectors (Qdrant)\nCategory Page → Top Gigs in Category\n\nOutput: 100-200 Candidates"]

    %% ── PILLAR 2: CTR & ENGAGEMENT ──────────────────────────────────────────
    C4 & C5 & C6 & C7 --> P2["📈 PILLAR 2 — Engagement Score\n\nGlobal CTR Signal\nDwell Time Score\nSave Signal Boost\nSkip Penalty\n\nTool: Redis + Kafka"]

    %% ── PILLAR 3: FREELANCER FACTORS ────────────────────────────────────────
    C8 & C9 & C10 & C11 --> P3["🧑‍💼 PILLAR 3 — Freelancer Quality Score\n\nRating Weight\nResponse Time Score\nDelivery Speed Score\nCancellation Penalty\nWorkload Penalty\n\nTool: PostgreSQL"]

    %% ── NOTE: SEO Pillar not used in Proactive mode (no query)
    CS --> R

    %% ── RANKING ENGINE ──────────────────────────────────────────────────────
    P2 & P3 --> R["⚖️ RANKING ENGINE\n\nDiscovery Score =\n(Engagement × 0.5) +\n(Freelancer Quality × 0.5)\n\nTop 20 Candidates Selected\n\nNote: No SEO pillar — no query exists"]

    %% ── MIXER ───────────────────────────────────────────────────────────────
    C12 & C13 --> M
    R --> M["🎛️ MIXER — Fairness Logic\n\nSlot 1-2 → Boosted Gigs (if category-relevant)\nSlot 3-4 → New Freelancer Boost (1-week)\nSlot 5-20 → Highest Discovery Score Gigs"]

    %% ── OUTPUT ──────────────────────────────────────────────────────────────
    M --> O["✅ FINAL OUTPUT\n20 Mixed Suggestions\nto Client Home / Gig Page"]
```

### B. Suggested Improvements
*   **Dual-Retrieval (Hybrid Search):** Combine **BM25 (Keyword)** for exact matches (e.g., "React Developer") and **Vector Search (Semantic)** for conceptual matches (e.g., "Web App Builder").
*   **Multi-Objective Ranking:** Instead of a single score, rank for multiple goals (CTR, Conversion, Retention) and use a weighted combination.
*   **Near-Line Feature Store:** Don't just rely on a static DB. Use a fast cache (Redis) to store "Hot Features" like "Last 10 minutes CTR" or "Current active workload".
*   **A/B Testing Framework:** Essential for validating that changes to the ranking algorithm actually improve business metrics.

---

## 2. Sovereign Open-Source Tech Stack

To ensure data sovereignty and avoid vendor lock-in, the system is designed to run entirely on open-source components that can be self-hosted.

| Component | Technology | Role |
| :--- | :--- | :--- |
| **Search Engine** | **OpenSearch** | Apache-licensed fork of Elasticsearch. Handles keyword search and filtering. |
| **Vector DB** | **Qdrant (Open Source)** | Local/Self-hosted vector database for semantic retrieval and embeddings. |
| **Feature Store** | **Redis / DragonflyDB** | Fast in-memory state for real-time engagement counters. |
| **ML Models** | **Sentence-Transformers** | Open-source embedding models (e.g., MiniLM, BERT) hosted via **Ollama** or **vLLM**. |
| **Workflow** | **Apache Airflow** | For batch processing of daily/weekly recommendation model training. |
| **Event Bus** | **Apache Kafka** | Distributed event streaming for logging interactions (clicks, purchases). |

---

## 3. Proactive Suggestions vs. Reactive Search

The system must handle two distinct user modes:

### A. Reactive Search (Query-Led)
*   **Trigger**: User types a specific query (e.g., "Python Developer").
*   **Goal**: Precision. Find the exact match for the requirement.
*   **Method**: Hybrid Search (OpenSearch BM25 + Vector Search).

### B. Proactive Suggestions (Context-Led)
*   **Trigger**: User lands on the Homepage or views a Gig.
*   **Goal**: Discovery & Serendipity. Suggest services the user didn't know they needed.
*   **Scenarios**:
    1.  **Discovery Feed (Home Page)**: "Recommended for You" based on past categories and trending services.
    2.  **Item-to-Item (Gig Page)**: "Similar Gigs" or "Clients also viewed".
    3.  **Complementary Suggestions**: "You hired a Designer, here are Copywriters for your landing page."

---

## 4. Core Ranking Factors

The system evaluates three primary pillars to determine the final order of gigs.

### Pillar 1: SEO (Retrieval Score)
Focuses on matching the query intent with gig metadata.
*   **Title Optimization**: High weight on exact and fuzzy matches.
*   **Description**: Keyword density and semantic relevance.
*   **Keywords/Tags**: Structured metadata provided by the freelancer.

### Pillar 2: CTR & Engagement (Implicit Feedback)
Measures how "interesting" a gig is to the average client.
*   **Dwell Time**: Milliseconds spent viewing the gig details.
*   **Skip Rate**: Did the user leave before 'X' ms? (Indicates clickbait or mismatch).
*   **Carousel Interaction**: Engagement with gig media/portfolio.
*   **Interest Signals**: Opening the gig, saving it for later, or "Add to Find Later".

### Pillar 3: Freelancer Factors (Trust & Quality)
Measures the reliability and performance of the service provider.
*   **Activity & Response**: How active they are and how fast they communicate.
*   **Delivery Performance**: Speed and completion rate of past orders.
*   **Review Sentiment**: Quality, politeness, and communication quality (extracted from text reviews).
*   **Reliability**: Cancellation rate (specifically due to freelancer fault) and recent reports.
*   **Availability**: "Workload Penalty" - Gigs are deprioritized if the freelancer has more than 'X' pending works.

---

## 5. The Result Mixer (The "20-Result" Rule)

To ensure a balanced and fair marketplace, every result set of 20 items is a curated mix:

1.  **Boosted Gigs (Revenue)**: Paid promotions pinned to the top (only if relevant to the query).
2.  **Relevant Gigs (Quality)**: Organic results with the highest combined SEO, CTR, and Freelancer scores.
3.  **New Freelancer Boost (Fairness)**: Artificial 1-week promotion for new joiners who meet the SEO requirements.

---

## 6. Evolution & Roadmap

*   **No Personalization (Current Phase)**: Focus is on "Global Wisdom" (what everyone likes) rather than individual history to reduce engineering complexity and latency.
*   **Sovereign Deployment**: Powered by **OpenSearch**, **Qdrant**, and **Redis** for total data control.
*   **Future Phase (Personalization)**: Transition to Two-Tower Neural Networks and Deep Ranking (Wide & Deep) once a dedicated engineering team is in place.

---

## Next Steps
1.  **Data Schema**: Define the Gig and Freelancer models with SEO and Performance fields.
2.  **Elasticsearch Setup**: Indexing the first batch of dummy data.
3.  **Simulation**: Use the `simulate_interactions.py` script to test CTR collection.
