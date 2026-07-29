import streamlit as st

st.set_page_config(
    page_title="EcoScan - Exchange",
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


.points-hero {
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


.clothing-card-wrap {
    background: white;
    border-radius: 16px;
    padding: 14px 16px 16px 16px;
    box-shadow: 0 4px 14px rgba(46,42,94,0.08);
    margin-bottom: 22px;
}
.clothing-image {
    background: linear-gradient(135deg, #EEF2FF, #E0E7FF);
    border-radius: 12px;
    height: 130px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 42px;
    margin-bottom: 12px;
}
.clothing-info {
    font-size: 13px;
    color: #2E2A5E;
    font-weight: 600;
    line-height: 1.7;
    margin-bottom: 4px;
}
.clothing-info .label {
    color: #8B8BA7;
    font-weight: 500;
}
.card-selected {
    outline: 2px solid #5A67D8;
}

/* Square "select" checkbox, corner-of-card look */
div[data-testid="stCheckbox"] {
    display: flex;
    justify-content: flex-end;
}
div[data-testid="stCheckbox"] label {
    gap: 0;
}
div[data-testid="stCheckbox"] label span:first-child {
    width: 22px !important;
    height: 22px !important;
    border-radius: 6px !important;
    border: 2px solid #B8C2F8 !important;
    background: #F4F5FC !important;
}
div[data-testid="stCheckbox"] label p {
    display: none;
}


.exchange-btn button {
    background: linear-gradient(135deg, #4C46B6, #2E2A5E) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    font-weight: 700 !important;
    padding: 10px 0 !important;
}
.exchange-btn button:disabled {
    opacity: 0.45 !important;
}
.bulk-btn button {
    background: white !important;
    color: #2E2A5E !important;
    border: 1px solid #D8DAF0 !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
}
</style>
""", unsafe_allow_html=True)


with st.sidebar:
    st.markdown("<div class='sidebar-logo'>🌿 EcoScan</div>", unsafe_allow_html=True)

    nav_items = [
        ("Home", "home.py"),
        ("my stuff", "pages/mystuff.py"),
        ("exchange", "pages/exchange.py"),
        ("vouchers", "pages/vouchers.py"),
        ("Profile", "pages/profile.py"),
    ]

    if "active_nav" not in st.session_state:
        st.session_state.active_nav = "exchange"

    for label, page_path in nav_items:
        if st.button(f"  {label}", key=f"nav_{label}", use_container_width=True):
            st.session_state.active_nav = label
            st.switch_page(page_path)


if "wardrobe_items" not in st.session_state:
    st.session_state.wardrobe_items = [
        {"id": 1, "type": "shirt", "season": "summer", "brand": "tommy"},
        {"id": 2, "type": "shirt", "season": "summer", "brand": "tommy"},
        {"id": 3, "type": "shirt", "season": "summer", "brand": "tommy"},
        {"id": 4, "type": "shirt", "season": "summer", "brand": "tommy"},
        {"id": 5, "type": "shirt", "season": "summer", "brand": "tommy"},
        {"id": 6, "type": "shirt", "season": "summer", "brand": "tommy"},
    ]

if "points_balance" not in st.session_state:
    st.session_state.points_balance = 10000

if "exchange_selected_ids" not in st.session_state:
    st.session_state.exchange_selected_ids = set()

POINTS_PER_ITEM = 500  # points earned for exchanging one item


def toggle_exchange_select(item_id):
    if item_id in st.session_state.exchange_selected_ids:
        st.session_state.exchange_selected_ids.discard(item_id)
    else:
        st.session_state.exchange_selected_ids.add(item_id)


def exchange_selected():
    n = len(st.session_state.exchange_selected_ids)
    if n == 0:
        return
    st.session_state.points_balance += n * POINTS_PER_ITEM
    st.session_state.wardrobe_items = [
        i for i in st.session_state.wardrobe_items
        if i["id"] not in st.session_state.exchange_selected_ids
    ]
    st.session_state.exchange_selected_ids.clear()



st.markdown("<div class='greeting'>Exchange</div>", unsafe_allow_html=True)
st.markdown(
    f"<div class='greeting-sub'>points: {st.session_state.points_balance:,}</div>",
    unsafe_allow_html=True
)


st.markdown(f"""
<div class='points-hero'>
    <div class='icon'>p</div>
    <div class='value'>{st.session_state.points_balance:,}</div>
    <div class='label'>Total Points</div>
</div>
""", unsafe_allow_html=True)


st.text_input(
    "Search",
    placeholder=" Search your items...",
    label_visibility="collapsed",
    key="exchange_search",
)

st.write("")

f_col1, f_col2, f_col3 = st.columns([2, 2, 5])
with f_col1:
    st.markdown(
        "<div class='filter-chip'>Filter: season, brand, type</div>",
        unsafe_allow_html=True
    )
with f_col2:
    st.markdown("<div class='exchange-btn'>", unsafe_allow_html=True)
    n_selected = len(st.session_state.exchange_selected_ids)
    if st.button(
        f"Exchange ({n_selected})" if n_selected else "Exchange",
        use_container_width=True,
        key="exchange_action_btn",
        disabled=(n_selected == 0),
    ):
        exchange_selected()
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

if st.session_state.exchange_selected_ids:
    d_col1, d_col2, d_col3 = st.columns([1, 4, 5])
    with d_col1:
        st.markdown("<div class='bulk-btn'>", unsafe_allow_html=True)
        if st.button("Deselect all", key="deselect_all_exchange", use_container_width=True):
            st.session_state.exchange_selected_ids.clear()
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)
    with d_col2:
        st.caption(
            f"Selected {n_selected} item(s) — worth {n_selected * POINTS_PER_ITEM:,} points"
        )

st.markdown(
    "<div class='section-title'>Your Items <span class='view-all'>View all &gt;</span></div>",
    unsafe_allow_html=True
)


items = st.session_state.wardrobe_items

if not items:
    st.info("Nothing left to exchange — add items on the My Stuff page first.")
else:
    cols_per_row = 3
    for row_start in range(0, len(items), cols_per_row):
        row_items = items[row_start:row_start + cols_per_row]
        cols = st.columns(cols_per_row)
        for col, item in zip(cols, row_items):
            with col:
                is_selected = item["id"] in st.session_state.exchange_selected_ids
                card_class = "clothing-card-wrap card-selected" if is_selected else "clothing-card-wrap"

                st.markdown(f"<div class='{card_class}'>", unsafe_allow_html=True)

                st.checkbox(
                    "Select",
                    value=is_selected,
                    key=f"exchange_select_{item['id']}",
                    on_change=toggle_exchange_select,
                    args=(item["id"],),
                )

                st.markdown(f"""
                    <div class='clothing-image'>o</div>
                    <div class='clothing-info'><span class='label'>type:</span> {item['type']}</div>
                    <div class='clothing-info'><span class='label'>season:</span> {item['season']}</div>
                    <div class='clothing-info'><span class='label'>brand:</span> {item['brand']}</div>
                """, unsafe_allow_html=True)

                st.markdown("</div>", unsafe_allow_html=True)