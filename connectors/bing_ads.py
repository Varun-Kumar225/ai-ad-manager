
import random

def get_bing_campaigns():
    """Simulates fetching enterprise campaign data from Microsoft Advertising API."""
    return [
        {
            "id": "b-301",
            "platform": "Bing",
            "name": "Bing_B2B_LeadGen",
            "status": "Active",
            "budget": 70.0,
            "clicks": random.randint(300, 600),
            "impressions": random.randint(4000, 7000),
            "spend": 68.00
        },
        {
            "id": "b-302",
            "platform": "Bing",
            "name": "Bing_Cloud_Demo_Video",
            "status": "Active",
            "budget": 45.0,
            "clicks": random.randint(8, 20), # Low performing video asset
            "impressions": random.randint(2000, 2500),
            "spend": 42.00
        }
    ]

def update_bing_budget(campaign_id, new_budget):
    """Simulates live budget modification on Bing network."""
    print(f"[API UPDATE] Microsoft Bing Campaign {campaign_id} budget updated to ${new_budget}")
    return True