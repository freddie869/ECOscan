
import streamlit as st

st.set_page_config(
    page_title="EcoScan",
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

/* Hide Streamlit's auto-generated multipage nav list at the top of the sidebar */
[data-testid="stSidebarNav"] {
    display: none;
}

/* Hide the rest of the top toolbar (menu/deploy) but keep it non-blocking */
[data-testid="stToolbar"] {
    visibility: hidden;
}
header {
    background: transparent;
}

/* Collapse button (shown inside the open sidebar) */
[data-testid="stSidebarCollapseButton"] button {
    background: #1E1B3A !important;
    border-radius: 10px !important;
}
[data-testid="stSidebarCollapseButton"] svg {
    fill: #FFFFFF !important;
}

/* Expand button (shown top-left once the sidebar is collapsed) */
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
.nav-item {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 12px 16px;
    border-radius: 12px;
    margin-bottom: 6px;
    font-size: 16px;
    font-weight: 500;
    cursor: pointer;
}
.nav-item.active {
    background: rgba(255,255,255,0.15);
}
.nav-item:hover {
    background: rgba(255,255,255,0.08);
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


.points-card {
    background: linear-gradient(135deg, #4C46B6, #2E2A5E);
    border-radius: 20px;
    padding: 24px 28px;
    color: white;
    margin: 20px 0;
}
.points-label {
    font-size: 14px;
    opacity: 0.8;
}
.points-value {
    font-size: 40px;
    font-weight: 800;
    margin-top: 4px;
}


.section-title {
    font-size: 20px;
    font-weight: 700;
    color: #2E2A5E;
    margin: 28px 0 12px 0;
}
.view-all {
    float: right;
    font-size: 14px;
    font-weight: 500;
    color: #5A67D8;
}


.card-grid {
    display: flex;
    gap: 16px;
    overflow-x: auto;
    padding-bottom: 8px;
}
.voucher-card {
    min-width: 220px;
    background: white;
    border-radius: 16px;
    padding: 18px;
    box-shadow: 0 4px 14px rgba(46,42,94,0.08);
}
.voucher-card .brand {
    font-size: 13px;
    color: #8B8BA7;
    margin-bottom: 6px;
}
.voucher-card .title {
    font-size: 16px;
    font-weight: 700;
    color: #2E2A5E;
    margin-bottom: 10px;
}
.voucher-card .cost {
    font-size: 14px;
    font-weight: 600;
    color: #5A67D8;
}
.redeem-btn {
    margin-top: 10px;
    background: #B8C2F8;
    color: white;
    border: none;
    border-radius: 20px;
    padding: 8px 0;
    width: 100%;
    font-weight: 600;
    cursor: pointer;
}
.redeem-btn:hover {
    background: black;
}

.offer-card {
    min-width: 260px;
    border-radius: 16px;
    padding: 20px;
    color: white;
    background: linear-gradient(135deg, #232048, #4C46B6);
}
.offer-card .offer-title {
    font-size: 15px;
    font-weight: 700;
    margin-bottom: 6px;
}
.offer-card .offer-desc {
    font-size: 13px;
    opacity: 0.85;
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
        ("Profile", "pages/profile.py"),
    ]

    if "active_nav" not in st.session_state:
        st.session_state.active_nav = "Home"

    for label, page_path in nav_items:
        active_class = "active" if st.session_state.active_nav == label else ""
        if st.button(f"  {label}", key=f"nav_{label}", use_container_width=True):
            st.session_state.active_nav = label
            if label != "Home":
                st.switch_page(page_path)

top_left, top_right = st.columns([2, 1])

with top_left:
    st.markdown("<div class='greeting'>Hi, user</div>", unsafe_allow_html=True)


with top_right:
    st.text_input("Search", placeholder=" Search vouchers, offers...", label_visibility="collapsed")

st.markdown("""
<div class='points-card'>
    <div class='points-label'>Current Balance</div>
    <div class='points-value'> 190k</div>
</div>
""", unsafe_allow_html=True)



st.markdown(
    "<div class='section-title'>Redeem Vouchers <span class='view-all'>View all &gt;</span></div>",
    unsafe_allow_html=True
)

vouchers = [
    {"brand": "Amazon", "title": "$10 Gift Card", "cost": "5,000 pts"},
    {"brand": "Starbucks", "title": "Free Coffee", "cost": "1,200 pts"},
    {"brand": "Uber", "title": "$5 Ride Credit", "cost": "2,500 pts"},
    {"brand": "Airbnb", "title": "$20 Travel Credit", "cost": "9,000 pts"},
]

v_cols = st.columns(len(vouchers))
for col, v in zip(v_cols, vouchers):
    with col:
        st.markdown(f"""
        <div class='voucher-card'>
            <div class='brand'>{v['brand']}</div>
            <div class='title'>{v['title']}</div>
            <div class='cost'>{v['cost']}</div>
        </div>
        """, unsafe_allow_html=True)
        st.button("Redeem", key=f"redeem_{v['brand']}", use_container_width=True)


st.markdown(
    "<div class='section-title'>Offers For You <span class='view-all'>View all &gt;</span></div>",
    unsafe_allow_html=True
)

offers = [
    {"title": "Link your card", "desc": "Earn points automatically on eligible spends."},
    {"title": "Refer & Earn", "desc": "Get up to 20,000 points on every referral."},
    {"title": "Double Points Weekend", "desc": "Earn 2x points on all purchases this weekend."},
]

o_cols = st.columns(len(offers))
for col, o in zip(o_cols, offers):
    with col:
        st.markdown(f"""
        <div class='offer-card'>
            <div class='offer-title'>{o['title']}</div>
            <div class='offer-desc'>{o['desc']}</div>
        </div>
        """, unsafe_allow_html=True)