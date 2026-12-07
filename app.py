import os
import streamlit as st
from dotenv import load_dotenv

from modules.data_loader import load_project_data
from modules.kpi_calculations import calculate_kpis, build_hourly_summary
from ai_modules.ai_insights import generate_operations_insights


# =====================================================
# 1. CONFIGURATION
# =====================================================

load_dotenv()

st.set_page_config(
    page_title="Blinkit | AI Operations Intelligence",
    page_icon="🟢",
    layout="wide",
    initial_sidebar_state="expanded",
)


# =====================================================
# 2. BLINKIT CUSTOM CSS
# =====================================================

st.markdown(
    """
<style>

/* ---------- GLOBAL ---------- */

.stApp {
    background-color: #FFFDF7;
    color: #1F1F1F;
    font-family: Arial, sans-serif;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

/* ---------- SIDEBAR ---------- */

[data-testid="stSidebar"] {
    background-color: #FFF5D6;
    border-right: 2px solid #F8CB45;
}

[data-testid="stSidebar"] .block-container {
    padding-top: 2rem;
}

[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #1F1F1F !important;
}

[data-testid="stSidebar"] p {
    color: #555555;
}

/* ---------- HEADINGS ---------- */

h1, h2, h3 {
    color: #202020 !important;
    font-weight: 750 !important;
}

h1 {
    letter-spacing: -1px;
}

h2 {
    border-bottom: 2px solid #F8CB45;
    padding-bottom: 8px;
    margin-top: 25px !important;
}

/* ---------- HEADER ---------- */

# .blinkit-header {
#     background: linear-gradient(110deg, #F8CB45, #FFE58A);
#     padding: 30px;
#     border-radius: 16px;
#     border: 1px solid #EFC13A;
#     margin-bottom: 20px;
#     box-shadow: 0 4px 12px rgba(0,0,0,0.05);
# }

.blinkit-header h1 {
    color: #202020 !important;
    font-size: 32px;
    margin: 0;
    padding: 0;
}

.blinkit-header p {
    color: #444444;
    font-size: 15px;
    margin-top: 9px;
    margin-bottom: 0;
}

/* ---------- BRAND LABEL ---------- */

# .brand-label {
#     display: inline-block;
#     background: #54B226;
#     color: white;
#     padding: 5px 12px;
#     border-radius: 20px;
#     font-size: 11px;
#     font-weight: bold;
#     letter-spacing: 1px;
#     margin-bottom: 12px;
# }

/* ---------- METRIC CARDS ---------- */

[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #F1D77A;
    border-left: 5px solid #54B226;
    border-radius: 12px;
    padding: 18px 15px;
    box-shadow: 0 3px 10px rgba(0,0,0,0.04);
    transition: transform 0.2s ease;
}

[data-testid="stMetric"]:hover {
    transform: translateY(-3px);
    border-left-color: #F8CB45;
}

[data-testid="stMetricLabel"] {
    color: #555555 !important;
    font-size: 13px;
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: #202020 !important;
    font-size: 25px;
    font-weight: 750;
}

/* ---------- BUTTONS ---------- */

.stButton > button {
    background-color: #54B226;
    color: #FFFFFF;
    border: 1px solid #54B226;
    border-radius: 9px;
    padding: 10px 22px;
    font-weight: 700;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    background-color: #428F1D;
    border-color: #428F1D;
    color: #FFFFFF;
}

.stButton > button:disabled {
    background-color: #D9D9D9;
    color: #777777;
    border: none;
}

/* ---------- SELECTBOX ---------- */

.stSelectbox > div > div {
    background-color: #FFFFFF;
    border-radius: 8px;
    border-color: #E5D8A9;
}

/* ---------- DATAFRAME ---------- */

[data-testid="stDataFrame"] {
    border: 1px solid #E8E1CD;
    border-radius: 10px;
    overflow: hidden;
}

/* ---------- CHARTS ---------- */

[data-testid="stVegaLiteChart"],
[data-testid="stArrowVegaLiteChart"] {
    background-color: #FFFFFF;
    border: 1px solid #EEE7D6;
    border-radius: 12px;
    padding: 10px;
}

/* ---------- EXPANDER ---------- */

[data-testid="stExpander"] {
    background-color: #FFFFFF;
    border: 1px solid #E9DFAF;
    border-radius: 10px;
}

/* ---------- ALERTS ---------- */

[data-testid="stAlert"] {
    border-radius: 10px;
}

/* ---------- AI INSIGHTS ---------- */

.ai-heading {
    background-color: #EAF6E3;
    border-left: 5px solid #54B226;
    padding: 15px 18px;
    border-radius: 8px;
    margin-bottom: 15px;
}

.ai-heading h3 {
    margin: 0;
    color: #327A19 !important;
    font-size: 19px;
}

/* ---------- DIVIDER & FOOTER ---------- */

hr {
    border-color: #F0D778;
}

.footer {
    text-align: center;
    color: #777777;
    font-size: 12px;
    padding: 20px 0 5px 0;
}

</style>
""",
    unsafe_allow_html=True,
)


# =====================================================
# 3. SIDEBAR BRANDING
# =====================================================

with st.sidebar:
    # Display logo if available
    logo_path = os.path.join("assets", "blinkit_logo.png")

    if os.path.exists(logo_path):
        st.image(logo_path, width=175)
    else:
        st.markdown(
            "<h1 style='color:#54B226;'>blinkit<span style='color:#F8CB45;'>.</span></h1>",
            unsafe_allow_html=True,
        )

    st.markdown("---")

    st.markdown("### 🟢 Operations Intelligence")

    st.caption("AI-powered Dark Store Analytics")

    st.markdown("---")

    st.markdown("**PROJECT MODULES**")
    st.markdown("📊 Operational Overview")
    st.markdown("🚚 Delivery Performance")
    st.markdown("⏱️ SLA Monitoring")
    st.markdown("🤖 AI Operations Insights")

    st.markdown("---")

    st.markdown("**TECH STACK**")
    st.caption("Python • SQL • Streamlit")
    st.caption("Groq API • Power BI")

    st.markdown("---")

    st.caption("Portfolio Project")
    st.caption("Synthetic operational dataset")


# =====================================================
# 4. MAIN DASHBOARD HEADER
# =====================================================

with st.container():
    st.caption("🟢 AI-POWERED ANALYTICS")

    st.title("Blinkit Operations Intelligence")

    st.markdown(
        "Monitor delivery performance, identify operational "
        "bottlenecks and generate AI-powered insights."
    )

    st.divider()

st.info(
    "This project uses synthetic data generated for analysis. "
    "Results should not be interpreted as actual Blinkit "
    "company performance."
)


# =====================================================
# 5. LOAD PROJECT DATA
# =====================================================


@st.cache_data
def get_data():
    return load_project_data()


try:
    data = get_data()

except Exception as exc:
    st.error(f"Unable to load project data: {exc}")
    st.stop()


orders = data["orders"]
delivery_data = data["delivery_data"]

if delivery_data.empty:
    st.warning("No valid delivered-order records were found for time-based analysis.")
    st.stop()


# =====================================================
# 6. STORE FILTER
# =====================================================

st.subheader("🏪 Store Performance Filter")

stores = ["All stores"] + sorted(delivery_data["Store_ID"].dropna().unique().tolist())

selected_store = st.selectbox("Select store", stores)

kpis = calculate_kpis(delivery_data, selected_store)

overall = kpis["overall"]


# =====================================================
# 7. OPERATIONAL KPI CARDS
# =====================================================

st.subheader("📊 Operational Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Delivered Orders", f"{overall['orders']:,}")

c2.metric(
    "Avg. Delivery Time",
    f"{overall['avg_total_min']:.2f} min"
    if overall["avg_total_min"] is not None
    else "N/A",
)

c3.metric(
    "SLA Breach Rate",
    f"{overall['sla_breach_rate_pct']:.1f}%"
    if overall["sla_breach_rate_pct"] is not None
    else "N/A",
)

c4.metric(
    "Evening Order Share",
    f"{kpis['evening_order_share_pct']:.1f}%"
    if kpis["evening_order_share_pct"] is not None
    else "N/A",
)


# =====================================================
# 8. EVENING VS OTHER HOURS
# =====================================================

st.subheader("🌙 Evening Peak vs. Other Hours")

comparison = []

for label, key in [
    ("Evening Peak (7 PM–9:59 PM)", "evening_peak_19_to_21"),
    ("Other Hours", "other_hours"),
]:
    row = {"Period": label}
    row.update(kpis[key])
    comparison.append(row)

st.dataframe(comparison, use_container_width=True, hide_index=True)


# =====================================================
# 9. HOURLY DELIVERY PERFORMANCE
# =====================================================

st.subheader("🚚 Delivery Performance by Order Hour")

hourly = build_hourly_summary(delivery_data, selected_store)

left, right = st.columns(2)

with left:
    st.markdown("**Average Delivery Time**")

    st.bar_chart(
        hourly.set_index("Order_Hour")[["Avg_Total_Delivery_Min"]],
        y_label="Minutes",
        color="#54B226",
    )

with right:
    st.markdown("**SLA Breach Rate**")

    st.line_chart(
        hourly.set_index("Order_Hour")[["SLA_Breach_Rate_Pct"]],
        y_label="Breach Rate (%)",
        color="#F0B900",
    )


# =====================================================
# 10. DATA QUALITY CHECKS
# =====================================================

with st.expander("🔍 View Data Quality Checks"):
    st.write(
        {
            "Orders in source file": int(len(orders)),
            "Delivery records in source file": int(len(data["deliveries"])),
            "Cancelled orders": int(
                (orders["Order_Status"].astype(str).str.lower() == "cancelled").sum()
            ),
            "Valid delivered orders analysed": int(len(delivery_data)),
            **data["data_quality"],
        }
    )


# =====================================================
# 11. AI OPERATIONS INSIGHTS
# =====================================================

st.markdown("---")

st.markdown(
    """
<div class="ai-heading">

    🤖 AI-Generated Operations Insights

</div>
""",
    unsafe_allow_html=True,
)

st.write(
    "Generate an AI-powered interpretation of your operational KPIs. "
    "All numerical calculations are performed in Python, while Groq "
    "is used only for explanations and recommendations."
)

api_key_available = bool(os.getenv("GROQ_API_KEY"))

if not api_key_available:
    st.warning(
        "Groq API key not found. Add GROQ_API_KEY to your "
        "local .env file to enable AI insights."
    )


if st.button(
    "✨ Generate AI Operations Insights",
    type="primary",
    disabled=not api_key_available,
    use_container_width=False,
):
    with st.spinner("🤖 AI is analysing your operational KPIs..."):
        try:
            insights = generate_operations_insights(kpis)

            st.success("AI Operations Insights generated successfully!")

            st.markdown(insights)

        except Exception as exc:
            st.error(f"Could not generate AI insights: {exc}")


# =====================================================
# 12. FOOTER
# =====================================================

st.markdown("---")

st.markdown(
    """
<div class="footer">

    Blinkit Operations Intelligence

    Built with Python | SQL | Streamlit | Groq AI<br>

    AI output is an analytical aid, not proof of root cause.
    Validate recommendations against operational context.

</div>
""",
    unsafe_allow_html=True,
)
