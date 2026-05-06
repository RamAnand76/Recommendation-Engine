from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./recommendation.db"
    REDIS_URL: str = "redis://localhost:6379/0"
    OPENSEARCH_URL: str = "http://localhost:9200"
    APP_NAME: str = "Freelance Recommendation System"
    
    # Mixing Config
    BOOSTED_SLOTS: int = 2
    NEW_FREELANCER_BOOST_DAYS: int = 7
    RESULTS_PER_PAGE: int = 20

    class Config:
        env_file = ".env"

settings = Settings()
