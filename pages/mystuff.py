import streamlit as st

st.set_page_config(
    page_title="EcoScan - My Stuff",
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

/* Make the tiny "select" checkbox look like a square box sitting
   in the corner of the card instead of a default streamlit checkbox */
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


.remove-btn button {
    background: #FFF0F0 !important;
    color: #D64545 !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
}
.add-clothes-btn button {
    background: linear-gradient(135deg, #4C46B6, #2E2A5E) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    font-weight: 700 !important;
    padding: 10px 0 !important;
}
.bulk-btn button {
    background: white !important;
    color: #2E2A5E !important;
    border: 1px solid #D8DAF0 !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
}
.bulk-btn-danger button {
    background: #D64545 !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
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
        st.session_state.active_nav = "my stuff"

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

if "selected_ids" not in st.session_state:
    st.session_state.selected_ids = set()

if "show_add_form" not in st.session_state:
    st.session_state.show_add_form = False

if "next_id" not in st.session_state:
    st.session_state.next_id = 7


def toggle_select(item_id):
    if item_id in st.session_state.selected_ids:
        st.session_state.selected_ids.discard(item_id)
    else:
        st.session_state.selected_ids.add(item_id)


def remove_item(item_id):
    st.session_state.wardrobe_items = [
        i for i in st.session_state.wardrobe_items if i["id"] != item_id
    ]
    st.session_state.selected_ids.discard(item_id)


def remove_selected():
    st.session_state.wardrobe_items = [
        i for i in st.session_state.wardrobe_items
        if i["id"] not in st.session_state.selected_ids
    ]
    st.session_state.selected_ids.clear()



top_left, top_right = st.columns([2, 1])
with top_left:
    st.markdown("<div class='greeting'>My Stuff</div>", unsafe_allow_html=True)
    st.markdown(
        "<div class='greeting-sub'>Everything you've listed for exchange</div>",
        unsafe_allow_html=True
    )
with top_right:
    st.text_input(
        "Search",
        placeholder="🔍 Search your items...",
        label_visibility="collapsed",
        key="search_query",
    )

st.write("")


f_col1, f_col2, f_col3 = st.columns([2, 2, 5])
with f_col1:
    st.markdown(
        "<div class='filter-chip'>Filter: season, brand, type</div>",
        unsafe_allow_html=True
    )
with f_col2:
    st.markdown("<div class='add-clothes-btn'>", unsafe_allow_html=True)
    if st.button(" Add Clothes", use_container_width=True, key="add_clothes_btn"):
        st.session_state.show_add_form = not st.session_state.show_add_form
    st.markdown("</div>", unsafe_allow_html=True)


if st.session_state.show_add_form:
    with st.container(border=True):
        st.markdown("**Add a new item**")
        c1, c2, c3 = st.columns(3)
        with c1:
            new_type = st.text_input("Type", value="shirt", key="new_type")
        with c2:
            new_season = st.text_input("Season", value="summer", key="new_season")
        with c3:
            new_brand = st.text_input("Brand", value="", key="new_brand")
        st.file_uploader("Photo (optional)", type=["png", "jpg", "jpeg"], key="new_photo")
        save_col, cancel_col = st.columns([1, 1])
        with save_col:
            if st.button("Save item", key="save_new_item", use_container_width=True):
                st.session_state.wardrobe_items.append({
                    "id": st.session_state.next_id,
                    "type": new_type or "item",
                    "season": new_season or "-",
                    "brand": new_brand or "-",
                })
                st.session_state.next_id += 1
                st.session_state.show_add_form = False
                st.rerun()
        with cancel_col:
            if st.button("Cancel", key="cancel_new_item", use_container_width=True):
                st.session_state.show_add_form = False
                st.rerun()


if st.session_state.selected_ids:
    b1, b2, b3 = st.columns([1, 1, 5])
    with b1:
        st.markdown("<div class='bulk-btn'>", unsafe_allow_html=True)
        if st.button("Deselect all", key="deselect_all", use_container_width=True):
            st.session_state.selected_ids.clear()
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)
    with b2:
        st.markdown("<div class='bulk-btn-danger'>", unsafe_allow_html=True)
        if st.button(
            f"🗑 Remove selected ({len(st.session_state.selected_ids)})",
            key="remove_selected",
            use_container_width=True,
        ):
            remove_selected()
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

st.markdown(
    "<div class='section-title'>Your Items <span class='view-all'>View all &gt;</span></div>",
    unsafe_allow_html=True
)


items = st.session_state.wardrobe_items

if not items:
    st.info("Your closet is empty — tap **Add Clothes** to list your first item.")
else:
    cols_per_row = 3
    for row_start in range(0, len(items), cols_per_row):
        row_items = items[row_start:row_start + cols_per_row]
        cols = st.columns(cols_per_row)
        for col, item in zip(cols, row_items):
            with col:
                is_selected = item["id"] in st.session_state.selected_ids
                card_class = "clothing-card-wrap card-selected" if is_selected else "clothing-card-wrap"

                st.markdown(f"<div class='{card_class}'>", unsafe_allow_html=True)

         
                st.checkbox(
                    "Select",
                    value=is_selected,
                    key=f"select_{item['id']}",
                    on_change=toggle_select,
                    args=(item["id"],),
                )

                st.markdown(f"""
                    <div class='clothing-image'>👕</div>
                    <div class='clothing-info'><span class='label'>type:</span> {item['type']}</div>
                    <div class='clothing-info'><span class='label'>season:</span> {item['season']}</div>
                    <div class='clothing-info'><span class='label'>brand:</span> {item['brand']}</div>
                """, unsafe_allow_html=True)

                st.markdown("<div class='remove-btn'>", unsafe_allow_html=True)
                if st.button("remove", key=f"remove_{item['id']}", use_container_width=True):
                    remove_item(item["id"])
                    st.rerun()
                st.markdown("</div>", unsafe_allow_html=True)

                st.markdown("</div>", unsafe_allow_html=True)