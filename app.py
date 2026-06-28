
import streamlit as st
import pandas as pd
from connectors.google_ads import get_google_campaigns
from connectors.meta_ads import get_meta_campaigns
from connectors.bing_ads import get_bing_campaigns
from ai_agent.optimizer import evaluate_and_optimize
from media_manager import analyze_ad_creatives, calculate_ml_thresholds

# Configure Web Page Layout
st.set_page_config(page_title="AI Autonomous Ad Manager", layout="wide")

st.title("🤖 Autonomous Multi-Channel AI Ad Platform")
st.subheader("Centralized Super-User Command Center (Google, Meta, Bing)")
st.markdown("---")

# Initialize persistent session state for data to track UI modifications dynamically
if "campaigns" not in st.session_state:
    raw = get_google_campaigns() + get_meta_campaigns() + get_bing_campaigns()
    # Calculate initial core metrics
    for c in raw:
        c["ctr"] = round((c["clicks"] / c["impressions"]) * 100, 2) if c["impressions"] > 0 else 0.0
        c["cpc"] = round(c["spend"] / c["clicks"], 2) if c["clicks"] > 0 else 0.0
    st.session_state.campaigns = raw

# Layout: High-Level High-Impact Metrics Rows
c1, c2, c3, c4 = st.columns(4)
df_current = pd.DataFrame(st.session_state.campaigns)
c1.metric("Total Active Channels", "3 Networks")
c2.metric("Aggregate Managed Spend", f"${df_current['spend'].sum():,.2f}")
c3.metric("Total Generated Clicks", f"{df_current['clicks'].sum():,}")
ml_threshold = calculate_ml_thresholds(st.session_state.campaigns)
c4.metric("Dynamic ML CTR Threshold", f"{ml_threshold}%")

st.markdown("### 📊 Live Channel Campaign Registry")
st.dataframe(df_current, use_container_width=True, hide_index=True)

# Interactive Trigger System Loop
st.markdown("### ⚙️ Autonomous AI Operations Control")
col_btn1, col_btn2 = st.columns(2)

if col_btn1.button("🚀 Run End-to-End AI Optimization Loop", type="primary"):
    st.markdown("---")
    st.info("🧠 **AI Agent Execution Trace Activated...**")
    
    # 1. Run optimization changes
    actions = evaluate_and_optimize(st.session_state.campaigns)
    
    # Apply mutating data matrix state
    for camp in st.session_state.campaigns:
        if camp["id"] in actions:
            camp["budget"] = actions[camp["id"]]["budget"]
            camp["status"] = actions[camp["id"]]["status"]
            
    st.success("✅ AI Optimization completed! Managed ad platform states updated successfully.")
    st.rerun()

if col_btn2.button("🎨 Run Gemini Multi-Modal Creative Analysis"):
    st.markdown("---")
    st.info("🔮 **Invoking Google Gemini Pro Vision/Text Layers...**")
    
    # Streamlit intercept trick: Redirect terminal prints to clean UI layout boxes
    with st.expander("Expand Detailed Gemini Creative Strategy Log", expanded=True):
        analyze_ad_creatives(st.session_state.campaigns)