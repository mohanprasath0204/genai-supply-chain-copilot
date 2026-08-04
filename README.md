# ⚡ GenAI EV Assembly Line Control Tower

## 📌 Executive Summary
An end-to-end operational risk intelligence engine designed to monitor 350+ EV assembly line SKUs and mitigate production stoppages. This tool bridges the gap between raw ERP inventory data and shop-floor execution by actively identifying safety-stock breaches and generating instant, AI-driven logistics mitigation strategies (e.g., Tugger Train re-routing, expedited supplier freight).

## 🛠️ Architecture & Tech Stack
* **Frontend:** Streamlit (Executive Operations Dashboard)
* **Backend API:** FastAPI (Python)
* **Database:** PostgreSQL via Supabase (Tracking real-time inventory vs. Lean safety stock)
* **AI Engine:** Google Gemini 3.6 Flash LLM (Root-cause analysis and operational advisory)

## ⚙️ Business Value
* **Downtime Prevention:** Instantly flags critical bottlenecks at specific assembly stations before lines are forced to halt.
* **Intelligent Automation:** Translates raw database queries into structured natural language action plans for supply chain managers.
* **Lean Integration:** Designed to support pull-based material flow and just-in-time (JIT) manufacturing principles.

## 🚀 How to Run Locally
1. Clone the repository.
2. Install dependencies: `pip install -r requirements.txt`
3. Create a `.env` file with your `DATABASE_URL` and `GEMINI_API_KEY`.
4. Boot the FastAPI backend: `uvicorn main:app --reload`
5. Launch the Streamlit Control Tower: `streamlit run app.py`
