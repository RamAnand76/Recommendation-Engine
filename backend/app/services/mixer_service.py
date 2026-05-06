from typing import List, Dict
from datetime import datetime, timedelta
from ..models.models import Gig

class MixerService:
    def __init__(self, boosted_limit: int = 2, new_boost_limit: int = 2):
        self.boosted_limit = boosted_limit
        self.new_boost_limit = new_boost_limit

    def mix_suggestions(self, ranked_items: List[Dict], limit: int = 20) -> List[Dict]:
        """
        Mixes results based on the client's rules:
        Boosted + Relevant + New
        """
        final_list = []
        
        # 1. Extract candidate groups
        boosted = [item for item in ranked_items if item["gig"].is_boosted]
        newbies = [item for item in ranked_items if item["gig"].freelancer.is_new]
        organic = [item for item in ranked_items if not item["gig"].is_boosted and not item["gig"].freelancer.is_new]

        # 2. Add Boosted Gigs (Up to limit)
        final_list.extend(boosted[:self.boosted_limit])

        # 3. Add New Freelancer Boost (Up to limit)
        # Avoid duplicates if a new freelancer is also boosted
        seen_ids = {item["gig"].id for item in final_list}
        for item in newbies:
            if item["gig"].id not in seen_ids:
                final_list.append(item)
                if len(final_list) >= (self.boosted_limit + self.new_boost_limit):
                    break
        
        # 4. Fill remaining slots with Organic Relevant Gigs
        seen_ids = {item["gig"].id for item in final_list}
        for item in ranked_items: # Iterate through all ranked items to maintain score order
            if item["gig"].id not in seen_ids:
                final_list.append(item)
                if len(final_list) >= limit:
                    break
        
        return final_list[:limit]
