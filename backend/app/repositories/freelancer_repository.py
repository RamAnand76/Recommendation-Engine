from sqlalchemy.orm import Session
from ..models.models import Freelancer
from typing import List, Optional

class FreelancerRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, freelancer_id: int) -> Optional[Freelancer]:
        return self.db.query(Freelancer).filter(Freelancer.id == freelancer_id).first()

    def get_new_freelancers(self, days: int = 7) -> List[Freelancer]:
        """
        Retrieves freelancers who joined within the last X days.
        """
        # Logic for filtering by date would go here
        return self.db.query(Freelancer).filter(Freelancer.is_new == True).all()

    def update_quality_metrics(self, freelancer_id: int, **metrics):
        freelancer = self.get_by_id(freelancer_id)
        if freelancer:
            for key, value in metrics.items():
                if hasattr(freelancer, key):
                    setattr(freelancer, key, value)
            self.db.commit()
        return freelancer
