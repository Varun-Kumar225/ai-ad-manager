# Autonomous Multi-Channel AI Ad Campaign Management Platform

An enterprise-grade, greenfield AI-driven marketing assistant built in modular Python and driven by an interactive Streamlit UI web dashboard. This platform automates data ingestion, processes heuristic performance analytics, and manages multi-modal creative assets across Google Ads, Microsoft Bing Ads, and Meta Ads (Facebook & Instagram).

---

## Project Core Objectives
* **Centralized Supervision:** Consolidate isolated campaign data metrics from multiple ad networks into a single, high-scannable super-user command center dashboard.
* **Deterministic Automation Loop:** Implement an autonomous closed-loop agent that scales up budgets on high-performing channels or pauses draining assets dynamically without manual human curation.
* **Dynamic Machine Learning Heuristics:** Eliminate fragile, hardcoded rule-based performance conditions (`if CTR < 1.5%`) by replacing them with a rolling data distribution outlier-tracking model.
* **Generative AI Asset Swapping:** Leverage the **Google Gemini SDK (`gemini-2.5-flash`)** to contextually diagnose underperforming visual banners, text copies, or video fragments, rewriting tailored strategic variations instantly.

---

## System Architecture

The software is engineered using a decoupled, decoupled design framework where individual network endpoints, backend data models, optimization processors, and frontend views are entirely separated.

```text
ai-ad-manager/
├── app.py                 # Core orchestration pipeline, session state, & Streamlit UI view
├── media_manager.py       # Data Science distribution threshold model & Gemini SDK Agent
├── requirements.txt       # Frozen environment production dependencies
├── .env                   # Local, secure environment variable file (Git-ignored)
├── .gitignore             # Credential protection guardrail
├── connectors/            # Mocked Production-level Ad Network API Webhooks
│   ├── google_ads.py
│   ├── meta_ads.py
│   └── bing_ads.py
└── ai_agent/              
    └── optimizer.py       # Autonomous deterministic portfolio balance engine
