import streamlit as st
import requests
import pandas as pd

# Page Configuration
st.set_page_config(
    page_title="EV Assembly Line Control Tower",
    page_icon="⚡",
    layout="wide"
)

BACKEND_URL = "http://127.0.0.1:8000"

# Title Header
st.title("⚡ EV Assembly Line Supply Chain Control Tower")
st.caption("Real-Time Inventory Risk Management & GenAI Operations Advisor")

# Sidebar - System Status
st.sidebar.header("⚙️ System Status")
try:
    inv_response = requests.get(f"{BACKEND_URL}/inventory")
    if inv_response.status_code == 200:
        raw_data = inv_response.json().get("data", [])
        df = pd.DataFrame(raw_data)
        st.sidebar.success("Database Connected")
    else:
        st.sidebar.error("Backend Connection Error")
        df = pd.DataFrame()
except Exception as e:
    st.sidebar.error(f"Backend Offline: {e}")
    df = pd.DataFrame()

if not df.empty:
    # Key Lean Metrics
    total_skus = len(df)
    critical_skus = df[df['inventory_level'] < df['safety_stock']]
    critical_count = len(critical_skus)
    affected_stations = critical_skus['station'].nunique()

    # KPI Row
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Active SKUs", total_skus)
    col2.metric("Critical Shortages", critical_count, delta=-critical_count, delta_color="inverse")
    col3.metric("High-Risk Assembly Stations", affected_stations)
    col4.metric("Line-Stop Risk Level", "HIGH" if critical_count > 10 else "NORMAL")

    st.markdown("---")

    # Layout Columns
    left_col, right_col = st.columns([1, 1])

    with left_col:
        st.subheader("⚠️ Critical Inventory Bottlenecks")
        st.caption("SKUs currently below required safety stock buffer")
        
        display_df = critical_skus[[
            'sku_id', 'description', 'station', 
            'inventory_level', 'safety_stock', 'supplier_name'
        ]].sort_values(by='inventory_level')
        
        st.dataframe(
            display_df, 
            use_container_width=True, 
            hide_index=True
        )

    with right_col:
        st.subheader("🤖 GenAI Supply Chain Co-Pilot")
        st.caption("Ask operational questions about material flow, root causes, or mitigation actions.")

        user_query = st.text_area(
            "Enter Operational Query:",
            value="Station 4 and Station 5 have critical shortages. What is the root cause, and how should we rebalance Milk Run / Tugger Train deliveries to avoid line stoppage?",
            height=100
        )

        if st.button("Analyze Risk & Generate Recommendations", type="primary"):
            with st.spinner("Analyzing inventory levels and evaluating logistics impact..."):
                try:
                    res = requests.post(
                        f"{BACKEND_URL}/query",
                        json={"question": user_query}
                    )
                    if res.status_code == 200:
                        ans = res.json().get("answer")
                        st.info("### 🎯 Co-Pilot Advisory Summary")
                        st.write(ans)
                    else:
                        st.error("Failed to fetch response from backend.")
                except Exception as ex:
                    st.error(f"Error connecting to AI Backend: {ex}")