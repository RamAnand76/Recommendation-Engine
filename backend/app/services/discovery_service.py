from typing import List
from ..repositories.gig_repository import GigRepository
from ..models.models import Gig

class DiscoveryService:
    def __init__(self, gig_repo: GigRepository):
        self.gig_repo = gig_repo

    def get_home_page_candidates(self) -> List[Gig]:
        """
        Retrieves a diverse set of high-performing candidates for the home page.
        Currently: Trending + Top per Category.
        """
        trending = self.gig_repo.get_trending(limit=50)
        # In a real app, we'd add diversity logic here
        return trending

    def get_similar_candidates(self, gig_id: int) -> List[Gig]:
        """
        Retrieves gigs similar to the target gig.
        Placeholder for Vector Search (Qdrant).
        Current: Same category matching.
        """
        target_gig = self.gig_repo.get_by_id(gig_id)
        if not target_gig:
            return []
        
        similar = self.gig_repo.get_by_category(target_gig.category, limit=50)
        # Exclude the current gig
        return [g for g in similar if g.id != gig_id]
