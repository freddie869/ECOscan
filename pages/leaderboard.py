import streamlit as st

st.set_page_config(
    page_title="EcoScan - Leaderboard",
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


.leaderboard-row {
    background: white;
    border-radius: 16px;
    padding: 14px 20px;
    box-shadow: 0 4px 14px rgba(46,42,94,0.08);
    margin-bottom: 14px;
    display: flex;
    align-items: center;
    justify-content: space-between;
}
.leaderboard-left {
    display: flex;
    align-items: center;
    gap: 14px;
}
.rank-badge {
    width: 34px;
    height: 34px;
    border-radius: 50%;
    border: 2px solid #B8C2F8;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 700;
    color: #2E2A5E;
    flex-shrink: 0;
}
.rank-badge.top {
    background: linear-gradient(135deg, #4C46B6, #2E2A5E);
    border-color: transparent;
    color: white;
}
.user-name {
    font-size: 15px;
    font-weight: 600;
    color: #2E2A5E;
}
.score-pill {
    background: #F4F5FC;
    border: 1px solid #D8DAF0;
    border-radius: 20px;
    padding: 8px 16px;
    font-size: 13px;
    font-weight: 700;
    color: #5A67D8;
    white-space: nowrap;
}
</style>
""", unsafe_allow_html=True)


with st.sidebar:
    st.markdown("<div class='sidebar-logo'> EcoScan</div>", unsafe_allow_html=True)

    nav_items = [
        ("Home", "home.py"),
        ("my stuff", "pages/mystuff.py"),
        ("exchange", "pages/exchange.py"),
        ("vouchers", "pages/vouchers.py"),
        ("leaderboard", "pages/leaderboard.py"),
        ("Profile", "pages/profile.py"),
    ]

    if "active_nav" not in st.session_state:
        st.session_state.active_nav = "leaderboard"

    for label, page_path in nav_items:
        if st.button(f"  {label}", key=f"nav_{label}", use_container_width=True):
            st.session_state.active_nav = label
            st.switch_page(page_path)


leaderboard_data = [
    {"rank": 1, "user": "user", "carbon_score": 100},
    {"rank": 2, "user": "user", "carbon_score": 50},
    {"rank": 3, "user": "user", "carbon_score": 25},
    {"rank": 4, "user": "user", "carbon_score": 10},
]


st.markdown("<div class='greeting'>Leaderboard</div>", unsafe_allow_html=True)
st.markdown(
    "<div class='greeting-sub'>Ranked by carbon score</div>",
    unsafe_allow_html=True
)

st.write("")


for entry in leaderboard_data:
    badge_class = "rank-badge top" if entry["rank"] == 1 else "rank-badge"
    st.markdown(f"""
    <div class='leaderboard-row'>
        <div class='leaderboard-left'>
            <div class='{badge_class}'>{entry['rank']}</div>
            <div class='user-name'>{entry['user']}</div>
        </div>
        <div class='score-pill'>carbon score: {entry['carbon_score']}</div>
    </div>
    """, unsafe_allow_html=True)