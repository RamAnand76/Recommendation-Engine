from sqlalchemy.orm import Session
from .core.database import SessionLocal, engine, Base
from .models import models
import random
from datetime import datetime, timedelta

def seed_data():
    db = SessionLocal()
    # Drop and recreate for a clean seed
    models.Base.metadata.drop_all(bind=engine)
    models.Base.metadata.create_all(bind=engine)

    print("Seeding Freelancers...")
    freelancers = []
    for i in range(15):
        is_new = (i < 5) # First 5 are new
        f = models.Freelancer(
            name=f"Expert {i}",
            email=f"expert{i}@example.com",
            rating=round(random.uniform(3.5, 5.0), 1),
            review_count=random.randint(5, 100),
            response_time_avg_sec=random.randint(300, 3600),
            delivery_speed_avg_hrs=round(random.uniform(2, 48), 1),
            cancellation_rate=round(random.uniform(0, 0.1), 2),
            pending_works_count=random.randint(0, 5),
            politeness_score=round(random.uniform(4.0, 5.0), 1),
            is_new=is_new,
            joined_at=datetime.utcnow() - (timedelta(days=random.randint(0, 30)))
        )
        db.add(f)
        freelancers.append(f)
    
    db.commit()

    print("Seeding Gigs...")
    categories = ["Web Development", "Graphic Design", "Content Writing", "Digital Marketing", "SEO"]
    for i in range(60):
        f = random.choice(freelancers)
        is_boosted = (i % 8 == 0)
        g = models.Gig(
            freelancer_id=f.id,
            title=f"Professional {random.choice(categories)} for you {i}",
            description="I will provide high quality service with money back guarantee.",
            tags=["freelance", "service", "pro"],
            category=random.choice(categories),
            price=random.randint(10, 1000),
            view_count=random.randint(100, 5000),
            click_count=random.randint(10, 500),
            total_dwell_time_ms=random.randint(50000, 5000000),
            save_count=random.randint(0, 50),
            is_boosted=is_boosted,
            created_at=datetime.utcnow() - (timedelta(days=random.randint(0, 14)))
        )
        db.add(g)
    
    db.commit()
    db.close()
    print("Database seeded successfully!")

if __name__ == "__main__":
    seed_data()
