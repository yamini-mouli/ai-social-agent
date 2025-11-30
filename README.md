# AI Social Media Content Agent

## Overview
This project is an **AI-driven Social Media Content Agent** that generates a multi-day social media content plan based on brand details, audience, platform and marketing goals.

It is built as a **minimum viable product (MVP)** for the Rooman Technologies **AI Product Developer Challenge**, focusing on real-world usability, reliability and product thinking.

## Key Features
- Generate content plan for multiple days (3–14)
- Multi-platform support (Instagram, LinkedIn, Twitter, Facebook)
- Custom tone & content goals
- Automatically generates:
  - Post ideas
  - Captions
  - Hashtags
  - Suggested post time
- Clean UI built using **Streamlit**
- **CSV export** for real-world use

## Tech Stack
| Component | Used |
|-----------|------|
| Frontend & App framework | Streamlit |
| Agent Logic | Python rule-based engine |
| Output format | HTML Table + CSV download |
| External APIs | None (offline reliable MVP) |

## Architecture
User → Streamlit UI → Agent Logic (Rule-based Engine)
↓
Content Plan
↓
HTML Table Renderer
↓
CSV Export

┌───────────────┐
│     User      │
│  (Web UI)     │
└───────┬───────┘
        │ Input Form
        ▼
┌──────────────────────────────┐
│        Streamlit UI          │
│  (Frontend + Interface)      │
└───────────┬──────────────────┘
            │ Calls
            ▼
┌──────────────────────────────┐
│    Agent Logic (Python)      │
│ Rule-based content generation│
└───────────┬──────────────────┘
            │ Outputs Plan
            ▼
┌──────────────────────────────┐
│      Table Renderer (HTML)   │
│     Display content visually │
└───────────┬──────────────────┘
            │ Export
            ▼
┌──────────────────────────────┐
│      CSV Export Engine       │
│   Downloadable content plan  │
└──────────────────────────────┘


## Why MVP without LLM Integration?
To ensure **stability, reliability and end-to-end functionality** for evaluation, this submission uses a lightweight deterministic engine.  
The system architecture is designed to seamlessly integrate **LLMs such as OpenAI/Groq/Gemini** in the next iteration.

Future upgrade path:
- Real AI-generated creative captions & trending tags
- Automatic AI image generation for post visuals
- Social media auto-scheduling via Meta/LinkedIn APIs
- User accounts & analytics dashboard

## Demo Flow
1. Enter brand & audience information
2. Select platforms, tone & marketing goal
3. Choose number of planning days
4. Click **Generate Plan**
5. View an auto-generated content strategy table
6. Download ready-to-use CSV

## Setup Instructions
```bash
git clone <repo-url>
cd ai-social-agent
pip install -r requirements.txt
streamlit run app.py

Team / Contributor
Yamini C



