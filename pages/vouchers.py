import streamlit as st

st.set_page_config(
    page_title="EcoScan - Vouchers",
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
.view-all {
    float: right;
    font-size: 14px;
    font-weight: 500;
    color: #5A67D8;
}


.filter-chip {
    background: white;
    border-radius: 14px;
    padding: 10px 16px;
    font-size: 13px;
    font-weight: 600;
    color: #2E2A5E;
    box-shadow: 0 4px 14px rgba(46,42,94,0.08);
    text-align: center;
}


    background: linear-gradient(135deg, #4C46B6, #2E2A5E);
    border-radius: 28px;
    padding: 36px 20px;
    color: white;
    margin: 10px auto 26px auto;
    max-width: 480px;
    text-align: center;
    box-shadow: 0 10px 30px rgba(46,42,94,0.25);
}
.points-hero .icon {
    font-size: 64px;
    line-height: 1;
    margin-bottom: 6px;
}
.points-hero .value {
    font-size: 44px;
    font-weight: 800;
}
.points-hero .label {
    font-size: 14px;
    opacity: 0.8;
    margin-top: 4px;
}


.voucher-card {
    background: white;
    border-radius: 16px;
    padding: 18px;
    box-shadow: 0 4px 14px rgba(46,42,94,0.08);
    margin-bottom: 14px;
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


.redeem-btn button {
    background: #B8C2F8 !important;
    color: white !important;
    border: none !important;
    border-radius: 20px !important;
    font-weight: 600 !important;
}
.redeem-btn button:hover {
    background: black !important;
}
.redeem-btn button:disabled {
    opacity: 0.45 !important;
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
        ("Profile", "pages/profile.py"),
    ]

    if "active_nav" not in st.session_state:
        st.session_state.active_nav = "vouchers"

    for label, page_path in nav_items:
        if st.button(f"  {label}", key=f"nav_{label}", use_container_width=True):
            st.session_state.active_nav = label
            st.switch_page(page_path)


if "points_balance" not in st.session_state:
    st.session_state.points_balance = 10000

if "vouchers_list" not in st.session_state:
    st.session_state.vouchers_list = [
        {"brand": "Amazon", "title": "$10 Gift Card", "cost": 5000},
        {"brand": "Starbucks", "title": "Free Coffee", "cost": 1200},
        {"brand": "Uber", "title": "$5 Ride Credit", "cost": 2500},
        {"brand": "Airbnb", "title": "$20 Travel Credit", "cost": 9000},
        {"brand": "Nike", "title": "$15 Store Credit", "cost": 6500},
        {"brand": "Spotify", "title": "1 Month Premium", "cost": 3000},
    ]


def redeem(cost, brand):
    if st.session_state.points_balance >= cost:
        st.session_state.points_balance -= cost
        st.toast(f"Redeemed {brand} voucher!", icon="🎉")


st.markdown("<div class='greeting'>Vouchers</div>", unsafe_allow_html=True)
st.markdown(
    f"<div class='greeting-sub'>points: {st.session_state.points_balance:,}</div>",
    unsafe_allow_html=True
)

st.markdown(f"""
<div class='points-hero'>
    <div class='icon'>💎</div>
    <div class='value'>{st.session_state.points_balance:,}</div>
    <div class='label'>Total Points</div>
</div>
""", unsafe_allow_html=True)


st.text_input(
    "Search",
    placeholder="🔍 Search vouchers...",
    label_visibility="collapsed",
    key="vouchers_search",
)

st.write("")

f_col1, f_col2 = st.columns([2, 5])
with f_col1:
    st.markdown(
        "<div class='filter-chip'>Filter: brand, cost, category</div>",
        unsafe_allow_html=True
    )

st.markdown(
    "<div class='section-title'>Redeem Vouchers <span class='view-all'>View all &gt;</span></div>",
    unsafe_allow_html=True
)


vouchers = st.session_state.vouchers_list
cols_per_row = 4

for row_start in range(0, len(vouchers), cols_per_row):
    row_vouchers = vouchers[row_start:row_start + cols_per_row]
    cols = st.columns(cols_per_row)
    for col, v in zip(cols, row_vouchers):
        with col:
            st.markdown(f"""
            <div class='voucher-card'>
                <div class='brand'>{v['brand']}</div>
                <div class='title'>{v['title']}</div>
                <div class='cost'>{v['cost']:,} pts</div>
            </div>
            """, unsafe_allow_html=True)

            st.markdown("<div class='redeem-btn'>", unsafe_allow_html=True)
            can_afford = st.session_state.points_balance >= v["cost"]
            if st.button(
                "Redeem",
                key=f"redeem_{v['brand']}_{row_start}",
                use_container_width=True,
                disabled=not can_afford,
            ):
                redeem(v["cost"], v["brand"])
                st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)