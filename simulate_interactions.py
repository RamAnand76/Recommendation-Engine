import requests
import random
import time

# Note: Updated to 8001 based on your current server port
BASE_URL = "http://localhost:8001"

def simulate_home_discovery():
    print("\n" + "="*60)
    print("🚀 STARTING PROACTIVE SUGGESTION SIMULATION")
    print("="*60)
    
    try:
        # 1. Fetch Home Page Suggestions
        print(f"📡 Fetching Home Page Feed from {BASE_URL}...")
        response = requests.get(f"{BASE_URL}/suggestions/home")
        data = response.json()
        results = data["results"]
        
        print(f"✅ Received {len(results)} suggestions.\n")
        
        # --- NEW: DISPLAY THE RESULTS ---
        print(f"{'RANK':<5} | {'ID':<3} | {'SCORE':<8} | {'TYPE':<8} | {'GIG TITLE':<40} | {'FREELANCER'}")
        print("-" * 100)
        for i, item in enumerate(results[:10]):
            g_type = "BOOSTED" if item['is_boosted'] else ("NEW" if item['freelancer']['is_new'] else "ORGANIC")
            title = (item['title'][:37] + '..') if len(item['title']) > 37 else item['title']
            print(f"#{i+1:<4} | {item['id']:<3} | {item['discovery_score']:<8} | {g_type:<8} | {title:<40} | {item['freelancer']['name']}")
        print("-" * 100 + "\n")

        # 2. Simulate user interactions on the feed
        print("🤖 Simulating user behavior...")
        for i, item in enumerate(results[:5]):
            # Higher items have higher probability of being seen/clicked
            if random.random() < (0.9 / (i + 1)):
                print(f"🖱️ User clicked: '{item['title']}'")
                requests.post(f"{BASE_URL}/feedback", params={
                    "gig_id": item["id"], 
                    "interaction_type": "click"
                })
                
                # Simulate deep interest
                rand = random.random()
                if rand > 0.7:
                    print(f"  💾 User SAVED the gig for later.")
                    requests.post(f"{BASE_URL}/feedback", params={"gig_id": item["id"], "interaction_type": "save"})
                elif rand > 0.4:
                    print(f"  ⏱️ User dwelled for 30s on the page.")
                    requests.post(f"{BASE_URL}/feedback", params={"gig_id": item["id"], "interaction_type": "dwell_30s"})
                
                # Simulate Similar Gig exploration
                if random.random() > 0.6:
                    print(f"  🔍 Exploring similar gigs to ID {item['id']}...")
                    sim_resp = requests.get(f"{BASE_URL}/suggestions/similar/{item['id']}")
                    sim_data = sim_resp.json()
                    print(f"     ✅ Found {len(sim_data['results'])} similar gigs.")

    except Exception as e:
        print(f"❌ Error: {e}. Ensure the server is running on {BASE_URL}")

if __name__ == "__main__":
    simulate_home_discovery()
