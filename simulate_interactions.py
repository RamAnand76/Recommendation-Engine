import requests
import random
import time

BASE_URL = "http://localhost:8000"

def simulate_feedback():
    print("Starting simulation...")
    # 1. Perform a search
    query = "Web Design"
    print(f"Searching for: {query}")
    try:
        response = requests.get(f"{BASE_URL}/search", params={"q": query})
        results = response.json()["results"]
        
        if not results:
            print("No results found. Make sure the server is running and seeded.")
            return

        # 2. Simulate user interactions
        for i, item in enumerate(results[:5]):
            # Higher items get more clicks
            if random.random() < (0.8 / (i + 1)):
                print(f"User clicked on: {item['title']} (ID: {item['id']})")
                requests.post(f"{BASE_URL}/feedback", params={
                    "gig_id": item["id"], 
                    "interaction_type": "click"
                })
                
                # Simulate dwell time
                if random.random() > 0.5:
                    print(f"User dwelled on: {item['title']}")
                    requests.post(f"{BASE_URL}/feedback", params={
                        "gig_id": item["id"], 
                        "interaction_type": "dwell_30s"
                    })

    except Exception as e:
        print(f"Error: {e}. Is the backend running?")

if __name__ == "__main__":
    simulate_feedback()
