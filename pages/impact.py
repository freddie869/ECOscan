import streamlit as st
import plotly.graph_objects as go

st.set_page_config(
    page_title="EcoScan - Impact",
    page_icon="o",
    layout="wide"
)


st.markdown("""
<style>
.stApp {
    background: linear-gradient(
        135deg,
        #FFF5EB 0%,
        #EEF2FF 50%,
        #E0E7FF 100%
    );
}

#MainMenu {visibility: hidden;}
footer {visibility: hidden;}

[data-testid="stSidebarNav"] {
    display: none;
}

[data-testid="stToolbar"] {
    visibility: hidden;
}
header {
    background: transparent;
}

[data-testid="stSidebarCollapseButton"] button {
    background: #1E1B3A !important;
    border-radius: 10px !important;
}
[data-testid="stSidebarCollapseButton"] svg {
    fill: #FFFFFF !important;
}

[data-testid="stExpandSidebarButton"] {
    visibility: visible !important;
    display: flex !important;
}
[data-testid="stExpandSidebarButton"] button {
    background: #1E1B3A !important;
    border-radius: 10px !important;
}
[data-testid="stExpandSidebarButton"] svg {
    fill: #FFFFFF !important;
}


[data-testid="stSidebar"] {
    background: #2E2A5E;
}
[data-testid="stSidebar"] * {
    color: #E8E8F5 !important;
}
.sidebar-logo {
    font-size: 22px;
    font-weight: 700;
    color: #FFFFFF;
    margin-bottom: 30px;
}


.greeting {
    font-size: 22px;
    font-weight: 700;
    color: #2E2A5E;
}
.greeting-sub {
    color: #8B8BA7;
    font-size: 14px;
}


.section-title {
    font-size: 20px;
    font-weight: 700;
    color: #2E2A5E;
    margin: 28px 0 12px 0;
}


.stat-card {
    background: white;
    border-radius: 16px;
    padding: 20px 22px;
    box-shadow: 0 4px 14px rgba(46,42,94,0.08);
}
.stat-label {
    font-size: 13px;
    color: #8B8BA7;
    font-weight: 500;
}
.stat-value {
    font-size: 30px;
    font-weight: 800;
    color: #2E2A5E;
    margin-top: 4px;
}
.stat-value.accent {
    color: #5A67D8;
}


.chart-card {
    background: white;
    border-radius: 20px;
    padding: 20px 24px 8px 24px;
    box-shadow: 0 4px 14px rgba(46,42,94,0.08);
    margin-top: 10px;
}
</style>
""", unsafe_allow_html=True)


with st.sidebar:
    st.markdown("<div class='sidebar-logo'>EcoScan</div>", unsafe_allow_html=True)

    nav_items = [
        ("Home", "home.py"),
        ("my stuff", "pages/mystuff.py"),
        ("exchange", "pages/exchange.py"),
        ("vouchers", "pages/vouchers.py"),
        ("leaderboard", "pages/leaderboard.py"),
        ("impact", "pages/impact.py"),
        ("Profile", "pages/profile.py"),
    ]

    if "active_nav" not in st.session_state:
        st.session_state.active_nav = "impact"

    for label, page_path in nav_items:
        if st.button(f"  {label}", key=f"nav_{label}", use_container_width=True):
            st.session_state.active_nav = label
            st.switch_page(page_path)


months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul"]
carbon_score = [10, 22, 35, 48, 60, 78, 100]
co2_saved_total = 42.6  # kg, cumulative


st.markdown("<div class='greeting'>Impact</div>", unsafe_allow_html=True)
st.markdown(
    "<div class='greeting-sub'>Your carbon journey over time</div>",
    unsafe_allow_html=True
)

st.write("")


s_col1, s_col2 = st.columns(2)
with s_col1:
    st.markdown(f"""
    <div class='stat-card'>
        <div class='stat-label'>Current Carbon Score</div>
        <div class='stat-value'>{carbon_score[-1]}</div>
    </div>
    """, unsafe_allow_html=True)
with s_col2:
    st.markdown(f"""
    <div class='stat-card'>
        <div class='stat-label'>Total CO2 Saved</div>
        <div class='stat-value accent'>{co2_saved_total} kg</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown(
    "<div class='section-title'>Carbon Score Over Time</div>",
    unsafe_allow_html=True
)


fig = go.Figure()
fig.add_trace(go.Scatter(
    x=months,
    y=carbon_score,
    mode="lines+markers",
    line=dict(color="#5A67D8", width=3, shape="spline"),
    marker=dict(size=7, color="#2E2A5E"),
    fill="tozeroy",
    fillcolor="rgba(90,103,216,0.12)",
    name="carbon score",
))

fig.update_layout(
    height=420,
    margin=dict(l=70, r=20, t=20, b=60),
    plot_bgcolor="rgba(0,0,0,0)",
    paper_bgcolor="rgba(0,0,0,0)",
    xaxis=dict(
        title=dict(text="time", font=dict(size=14, color="#2E2A5E")),
        showgrid=False,
        color="#8B8BA7",
        linecolor="#D8DAF0",
    ),
    yaxis=dict(
        title=dict(text="carbon score", font=dict(size=14, color="#2E2A5E")),
        showgrid=True,
        gridcolor="#EEF0FA",
        color="#8B8BA7",
        linecolor="#D8DAF0",
    ),
    font=dict(color="#2E2A5E"),
    showlegend=False,
)

st.markdown("<div class='chart-card'>", unsafe_allow_html=True)
st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
st.markdown("</div>", unsafe_allow_html=True)