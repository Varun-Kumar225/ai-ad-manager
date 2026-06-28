
import random

def get_google_campaigns():
    """
    Simulates fetching campaign data from Google Ads API.
    """
    # Mocking real API response data structure
    return [
        {
            "id": "g-101",
            "platform": "Google",
            "name": "Search_Brand_Awareness",
            "status": "Active",
            "budget": 50.0,
            "clicks": random.randint(100, 500),
            "impressions": random.randint(2000, 5000),
            "spend": 45.50
        },
        {
            "id": "g-102",
            "platform": "Google",
            "name": "Search_Performance_Max",
            "status": "Active",
            "budget": 120.0,
            "clicks": random.randint(10, 50),       # Lower performance for AI to detect
            "impressions": random.randint(3000, 4000),
            "spend": 115.00
        }
    ]

def update_google_budget(campaign_id, new_budget):
    """Simulates updating budget via Google API"""
    print(f"[API UPDATE] Google Campaign {campaign_id} budget updated to ${new_budget}")
    return True