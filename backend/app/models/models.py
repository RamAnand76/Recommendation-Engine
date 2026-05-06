from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, JSON, ForeignKey, BigInteger
from sqlalchemy.orm import relationship
from datetime import datetime
from ..core.database import Base

class Freelancer(Base):
    __tablename__ = "freelancers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    
    # Pillar 3: Freelancer Factors
    rating = Column(Float, default=0.0)
    projects_completed = Column(Integer, default=0)
    review_count = Column(Integer, default=0)
    response_time_avg_sec = Column(Integer, default=0)
    delivery_speed_avg_hrs = Column(Float, default=0.0)
    cancellation_rate = Column(Float, default=0.0) # Due to freelancer fault
    report_count_recent = Column(Integer, default=0)
    pending_works_count = Column(Integer, default=0)
    
    # Qualitative metrics (extracted from reviews)
    politeness_score = Column(Float, default=0.0)
    communication_quality = Column(Float, default=0.0)
    
    # New Freelancer Boost logic
    is_new = Column(Boolean, default=True)
    joined_at = Column(DateTime, default=datetime.utcnow)
    
    # Engagement
    profile_interest_count = Column(Integer, default=0)
    
    gigs = relationship("Gig", back_populates="freelancer")

class Gig(Base):
    __tablename__ = "gigs"

    id = Column(Integer, primary_key=True, index=True)
    freelancer_id = Column(Integer, ForeignKey("freelancers.id"))
    
    # Pillar 1: SEO
    title = Column(String, index=True)
    description = Column(String)
    tags = Column(JSON) # Keywords/Tags
    category = Column(String, index=True)
    price = Column(Float)

    # Pillar 2: CTR & Engagement
    view_count = Column(Integer, default=0)
    click_count = Column(Integer, default=0)
    total_dwell_time_ms = Column(BigInteger, default=0)
    skip_count = Column(Integer, default=0) # Left before 'X' ms
    carousel_interaction_count = Column(Integer, default=0)
    save_count = Column(Integer, default=0) # "Add to Find Later"
    
    # Revenue / Mixing
    is_boosted = Column(Boolean, default=False)
    embedding = Column(JSON, nullable=True) # Vector embedding for semantic matching
    created_at = Column(DateTime, default=datetime.utcnow)

    freelancer = relationship("Freelancer", back_populates="gigs")
