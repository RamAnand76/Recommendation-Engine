import requests
import random
import time

BASE_URL = "http://localhost:8000"

def simulate_home_discovery():
    print("🚀 Starting Proactive Suggestion Simulation...")
    try:
        # 1. Fetch Home Page Suggestions
        print(f"📡 Fetching Home Page Feed...")
        response = requests.get(f"{BASE_URL}/suggestions/home")
        data = response.json()
        results = data["results"]
        
        print(f"✅ Received {len(results)} suggestions.")
        
        # 2. Simulate user interactions on the feed
        for i, item in enumerate(results[:10]):
            # Higher items have higher probability of being seen/clicked
            if random.random() < (0.9 / (i + 1)):
                print(f"🖱️ User clicked: {item['title']} (Score: {item['discovery_score']})")
                requests.post(f"{BASE_URL}/feedback", params={
                    "gig_id": item["id"], 
                    "interaction_type": "click"
                })
                
                # Simulate deep interest
                rand = random.random()
                if rand > 0.7:
                    print(f"💾 User SAVED the gig.")
                    requests.post(f"{BASE_URL}/feedback", params={"gig_id": item["id"], "interaction_type": "save"})
                elif rand > 0.4:
                    print(f"⏱️ User dwelled for 30s.")
                    requests.post(f"{BASE_URL}/feedback", params={"gig_id": item["id"], "interaction_type": "dwell_30s"})
                
                # Simulate Similar Gig exploration
                if random.random() > 0.6:
                    print(f"🔍 Exploring similar gigs to ID {item['id']}...")
                    sim_resp = requests.get(f"{BASE_URL}/suggestions/similar/{item['id']}")
                    sim_results = sim_resp.json()["results"]
                    print(f"   Found {len(sim_results)} similar gigs.")

    except Exception as e:
        print(f"❌ Error: {e}. Ensure the server is running on {BASE_URL}")

if __name__ == "__main__":
    simulate_home_discovery()
