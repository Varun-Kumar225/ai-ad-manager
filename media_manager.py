import os
import streamlit as st
import numpy as np
from google import genai
from dotenv import load_dotenv  # <-- Import the dotenv loader

# Load the environment variables from the secret .env file
load_dotenv()

# Securely grab the key from your computer's local environment memory
api_key = os.environ.get("GEMINI_API_KEY")

# Pass it cleanly to the Gemini Client
client = genai.Client(api_key=api_key)


def calculate_ml_thresholds(campaigns):
    """
    Data Science Heuristic: Employs standard deviation outlier tracking
    to establish responsive action boundaries based on historical variance.
    """
    ctrs = [camp["ctr"] for camp in campaigns]
    if not ctrs:
        return 1.5
    mean_ctr = np.mean(ctrs)
    std_ctr = np.std(ctrs)
    
    # Standard statistical variance filtering model
    anomaly_boundary = mean_ctr - (0.5 * std_ctr)
    return round(anomaly_boundary, 2)

def generate_ai_marketing_strategy(campaign_name, platform, asset_metadata, current_ctr, current_cpc):
    """
    Generative AI Agent: Evaluates platform metadata contexts alongside running account metrics
    to deliver professional growth-hacking optimizations via LLM vision/text capabilities.
    """
    try:
        prompt = f"""
        You are an elite automated AI growth hacker overseeing an enterprise multi-channel campaign portfolio.
        
        Diagnose the technical conversion failure of this creative asset:
        - Campaign: {campaign_name} [{platform}]
        - Asset Framework Class: {asset_metadata['type']}
        - System Filename: {asset_metadata['asset_name']}
        - Source Material Content: "{asset_metadata.get('text', asset_metadata.get('details', 'Multi-variant media element'))}"
        - Runtime Metrics: CTR is {current_ctr}%, CPC is ${current_cpc}
        
        Provide:
        1. Diagnosis: A concise brief outlining why this element is failing user engagement benchmarks.
        2. Optimized Variant: Write a high-converting exact alternative ad copy structure or strategic layout guide.
        
        Keep your final output strictly under 4 lines, organized cleanly. Do not use conversational introductory text.
        """
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
        )
        return response.text.strip()
    except Exception as e:
        return f"Creative modification advised: Re-script asset baseline assets of {asset_metadata['asset_name']} to optimize client conversion intents."

def analyze_ad_creatives(campaigns):
    # Establish dynamic metrics boundary line
    dynamic_threshold = calculate_ml_thresholds(campaigns)
    st.info(f"📐 **ML Population Metrics Analysis:** Core running baseline set to **{dynamic_threshold}% CTR**. Initiating targeted content scans...")
    
    # Production-level relational mock database dictionary for text, image banners, and video
    campaign_assets = {
        "g-102": {"type": "Text Description Copy", "asset_name": "PMax_Promo_v1", "text": "Buy now! Cheap deals inside!"},
        "m-202": {"type": "Dynamic Image Banner", "asset_name": "FB_Static_Banner_Blue.png", "details": "Static corporate blue palette backdrop showcasing generic flat UI buttons with text overlay."},
        "b-302": {"type": "Rich Video Content Fragment", "asset_name": "Bing_Search_Video_Snippet.mp4", "details": "15-second loop of rotating code window graphics describing cloud cost savings metrics charts."}
    }
    
    for camp in campaigns:
        if camp["ctr"] < dynamic_threshold:
            camp_id = camp["id"]
            if camp_id in campaign_assets:
                asset = campaign_assets[camp_id]
                
                with st.expander(f"⚠️ Performance Deficit Flagged: {camp['name']} ({camp['platform']})", expanded=True):
                    st.write(f"**Identified Low Performer:** `{asset['asset_name']}` ({asset['type']})")
                    st.caption("🤖 Running contextual Gemini analysis matrix tracking asset configuration rules...")
                    
                    # Generate real-world intelligence insights from the live Gemini API package link
                    ai_recommendation = generate_ai_marketing_strategy(
                        camp["name"], camp["platform"], asset, camp["ctr"], camp["cpc"]
                    )
                    st.markdown(f"**AI Strategy Resolution Directives:**\n{ai_recommendation}")