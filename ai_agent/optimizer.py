
from connectors.google_ads import update_google_budget
from connectors.meta_ads import update_meta_status
from connectors.bing_ads import update_bing_budget
import streamlit as st

def evaluate_and_optimize(campaigns):
    actions_taken = {}
    
    for camp in campaigns:
        ctr = camp["ctr"]
        cpc = camp["cpc"]
        camp_id = camp["id"]
        platform = camp["platform"]
        name = camp["name"]
        
        # Scenario A: High-performing asset detected -> Scale budget metrics up automatically
        if ctr > 4.0:
            new_budget = round(camp["budget"] * 1.2, 2)
            st.write(f"📈 **[Scaling Signal]** `{name}` ({platform}) is crushing it! Scaling budget to **${new_budget}**.")
            actions_taken[camp_id] = {"budget": new_budget, "status": "Active"}
            
            if platform == "Google":
                update_google_budget(camp_id, new_budget)
            elif platform == "Bing":
                update_bing_budget(camp_id, new_budget)
                
        # Scenario B: Target asset bleeding spend -> Execute active budget reduction or suspension
        elif ctr < 1.5 and cpc > 2.00:
            st.write(f"🛑 **[Deficit Alert]** `{name}` ({platform}) breached health criteria. Triggering mitigation response...")
            if platform == "Google":
                new_budget = round(camp["budget"] * 0.5, 2)
                update_google_budget(camp_id, new_budget)
                actions_taken[camp_id] = {"budget": new_budget, "status": "Active"}
            elif platform == "Bing":
                new_budget = round(camp["budget"] * 0.5, 2)
                update_bing_budget(camp_id, new_budget)
                actions_taken[camp_id] = {"budget": new_budget, "status": "Active"}
            elif platform == "Meta":
                update_meta_status(camp_id, "PAUSED")
                actions_taken[camp_id] = {"budget": camp["budget"], "status": "PAUSED"}
                st.write(f" └─ Active API State Change executed: Forced Status to `PAUSED` for tracking token `{camp_id}`.")
        else:
            st.write(f"🔹 `{name}` ({platform}) status checked: Asset is within variance guidelines.")
            
    return actions_taken