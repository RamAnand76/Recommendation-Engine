from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from .core.database import get_db, engine, Base
from .models import models
from .repositories.gig_repository import GigRepository
from .services.discovery_service import DiscoveryService
from .services.ranking_service import RankingService
from .services.mixer_service import MixerService
from .schemas.schemas import SuggestionResponse, GigResponse

# Initialize DB
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Freelance Recommendation System")

def get_services(db: Session = Depends(get_db)):
    gig_repo = GigRepository(db)
    discovery = DiscoveryService(gig_repo)
    ranking = RankingService()
    mixer = MixerService()
    return discovery, ranking, mixer

@app.get("/suggestions/home", response_model=SuggestionResponse)
def get_home_suggestions(services: tuple = Depends(get_services)):
    discovery, ranking, mixer = services
    
    # 1. Candidate Selection
    candidates = discovery.get_home_page_candidates()
    
    # 2. Ranking
    ranked_items = ranking.rank_candidates(candidates)
    
    # 3. Mixing
    final_results = mixer.mix_suggestions(ranked_items)
    
    # Format Response
    response_items = []
    for item in final_results:
        gig = item["gig"]
        response_items.append(
            GigResponse(
                id=gig.id,
                title=gig.title,
                description=gig.description,
                category=gig.category,
                price=gig.price,
                is_boosted=gig.is_boosted,
                freelancer=gig.freelancer,
                discovery_score=round(item["score"], 4)
            )
        )
    
    return SuggestionResponse(
        context="home_page",
        results=response_items,
        count=len(response_items)
    )

@app.get("/suggestions/similar/{gig_id}", response_model=SuggestionResponse)
def get_similar_suggestions(gig_id: int, services: tuple = Depends(get_services)):
    discovery, ranking, mixer = services
    
    # 1. Candidate Selection
    candidates = discovery.get_similar_candidates(gig_id)
    if not candidates:
        raise HTTPException(status_code=404, detail="Gig not found or no similar gigs")
    
    # 2. Ranking
    ranked_items = ranking.rank_candidates(candidates)
    
    # 3. Mixing (Limited to 10 for similar view)
    final_results = mixer.mix_suggestions(ranked_items, limit=10)
    
    # Format Response
    response_items = []
    for item in final_results:
        gig = item["gig"]
        response_items.append(
            GigResponse(
                id=gig.id,
                title=gig.title,
                description=gig.description,
                category=gig.category,
                price=gig.price,
                is_boosted=gig.is_boosted,
                freelancer=gig.freelancer,
                discovery_score=round(item["score"], 4)
            )
        )
    
    return SuggestionResponse(
        context=f"similar_to_{gig_id}",
        results=response_items,
        count=len(response_items)
    )
    
@app.post("/feedback")
def log_interaction(gig_id: int, interaction_type: str, db: Session = Depends(get_db)):
    """
    Logs user interactions and updates the CTR/Engagement metrics in real-time.
    """
    repo = GigRepository(db)
    metrics = {}
    
    if interaction_type == "click":
        metrics["click_count"] = 1
    elif interaction_type == "dwell_30s":
        metrics["total_dwell_time_ms"] = 30000
    elif interaction_type == "save":
        metrics["save_count"] = 1
    elif interaction_type == "skip":
        metrics["skip_count"] = 1
    elif interaction_type == "carousel":
        metrics["carousel_interaction_count"] = 1
    
    repo.update_metrics(gig_id, **metrics)
    return {"status": "success", "logged": interaction_type}
