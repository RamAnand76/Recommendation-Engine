from typing import List, Dict
from ..models.models import Gig

class RankingService:
    def calculate_discovery_score(self, gig: Gig) -> float:
        """
        Calculates the proactive discovery score based on 
        Engagement (50%) and Freelancer Quality (50%).
        """
        engagement_score = self._get_engagement_score(gig)
        quality_score = self._get_freelancer_quality_score(gig)
        
        return (engagement_score * 0.5) + (quality_score * 0.5)

    def _get_engagement_score(self, gig: Gig) -> float:
        # 1. CTR (Clicks / Views)
        ctr = (gig.click_count / gig.view_count) if gig.view_count > 0 else 0.05
        ctr_factor = min(ctr * 10, 1.0) # Assume 10% CTR is perfect
        
        # 2. Dwell Time (Avg Dwell vs 30s benchmark)
        avg_dwell = (gig.total_dwell_time_ms / gig.click_count) if gig.click_count > 0 else 0
        dwell_factor = min(avg_dwell / 30000, 1.0)
        
        # 3. Saves (Popularity signal)
        save_factor = min(gig.save_count / 20, 1.0) # Assume 20 saves is high
        
        return (ctr_factor * 0.4) + (dwell_factor * 0.4) + (save_factor * 0.2)

    def _get_freelancer_quality_score(self, gig: Gig) -> float:
        f = gig.freelancer
        if not f: return 0.0
        
        # 1. Rating
        rating_factor = f.rating / 5.0
        
        # 2. Response Time (Fast < 1hr)
        # Normalize: 1.0 if < 1hr, 0.0 if > 24hrs
        response_factor = max(1 - (f.response_time_avg_sec / 86400), 0)
        
        # 3. Workload Penalty
        workload_factor = max(1 - (f.pending_works_count / 10), 0)
        
        # 4. Reliability (Cancellation rate penalty)
        reliability_factor = 1.0 - f.cancellation_rate

        # 5. Experience (Projects Completed - 100+ is Expert)
        experience_factor = min(f.projects_completed / 100, 1.0)
        
        # Weighted Quality Score
        return (rating_factor * 0.3) + (response_factor * 0.15) + (workload_factor * 0.15) + (reliability_factor * 0.2) + (experience_factor * 0.2)

    def rank_candidates(self, candidates: List[Gig]) -> List[Dict]:
        scored = []
        for gig in candidates:
            score = self.calculate_discovery_score(gig)
            scored.append({"gig": gig, "score": score})
        
        # Sort by score descending
        return sorted(scored, key=lambda x: x["score"], reverse=True)
