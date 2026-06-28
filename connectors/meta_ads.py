
import random

def get_meta_campaigns():
    """
    Simulates fetching campaign data from Meta Graph API (Facebook/Instagram).
    """
    return [
        {
            "id": "m-201",
            "platform": "Meta",
            "name": "Insta_Story_Conversion",
            "status": "Active",
            "budget": 80.0,
            "clicks": random.randint(400, 800),
            "impressions": random.randint(6000, 9000),
            "spend": 75.00
        },
        {
            "id": "m-202",
            "platform": "Meta",
            "name": "FB_Feed_Retargeting",
            "status": "Active",
            "budget": 30.0,
            "clicks": random.randint(5, 15),         # Poor performing ad
            "impressions": random.randint(1000, 1500),
            "spend": 28.50
        }
    ]

def update_meta_status(campaign_id, status):
    """Simulates pausing/activating a campaign via Meta API"""
    print(f"[API UPDATE] Meta Campaign {campaign_id} status changed to {status}")
    return True