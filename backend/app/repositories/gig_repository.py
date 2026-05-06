from sqlalchemy.orm import Session
from ..models.models import Gig
from typing import List, Optional

class GigRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, gig_id: int) -> Optional[Gig]:
        return self.db.query(Gig).filter(Gig.id == gig_id).first()

    def get_all(self, limit: int = 100) -> List[Gig]:
        return self.db.query(Gig).limit(limit).all()

    def get_trending(self, limit: int = 20) -> List[Gig]:
        """
        Retrieves gigs with high click velocity. 
        For MVP, we sort by click_count.
        """
        return self.db.query(Gig).order_by(Gig.click_count.desc()).limit(limit).all()

    def get_by_category(self, category: str, limit: int = 20) -> List[Gig]:
        return self.db.query(Gig).filter(Gig.category == category).limit(limit).all()

    def get_boosted(self) -> List[Gig]:
        return self.db.query(Gig).filter(Gig.is_boosted == True).all()

    def update_metrics(self, gig_id: int, **metrics):
        gig = self.get_by_id(gig_id)
        if gig:
            for key, value in metrics.items():
                if hasattr(gig, key):
                    current_val = getattr(gig, key)
                    setattr(gig, key, current_val + value)
            self.db.commit()
            self.db.refresh(gig)
        return gig
