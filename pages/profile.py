import streamlit as st

st.set_page_config(
    page_title="EcoScan - Profile",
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


.field-label {
    font-size: 14px;
    font-weight: 700;
    color: #2E2A5E;
    margin: 22px 0 8px 0;
}


.avatar-circle {
    width: 64px;
    height: 64px;
    border-radius: 50%;
    background: linear-gradient(135deg, #4C46B6, #2E2A5E);
    display: flex;
    align-items: center;
    justify-content: center;
    color: white;
    font-size: 26px;
    font-weight: 700;
    box-shadow: 0 4px 14px rgba(46,42,94,0.15);
}


.profile-card {
    background: white;
    border-radius: 20px;
    padding: 24px 28px 8px 28px;
    box-shadow: 0 4px 14px rgba(46,42,94,0.08);
    margin-top: 10px;
}

/* Style Streamlit text inputs to look like the rounded outline
   fields in the wireframe */
div[data-testid="stTextInput"] input {
    border-radius: 12px !important;
    border: 1.5px solid #D8DAF0 !important;
    padding: 10px 14px !important;
    background: #FBFBFF !important;
    color: #2E2A5E !important;
    font-weight: 500 !important;
}
div[data-testid="stTextInput"] input:disabled {
    color: #8B8BA7 !important;
    background: #F4F5FA !important;
}


.save-btn button {
    background: linear-gradient(135deg, #4C46B6, #2E2A5E) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    font-weight: 700 !important;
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
        st.session_state.active_nav = "Profile"

    for label, page_path in nav_items:
        if st.button(f"  {label}", key=f"nav_{label}", use_container_width=True):
            st.session_state.active_nav = label
            st.switch_page(page_path)


if "profile_first_name" not in st.session_state:
    st.session_state.profile_first_name = "user"
if "profile_last_name" not in st.session_state:
    st.session_state.profile_last_name = ""
if "profile_email" not in st.session_state:
    st.session_state.profile_email = "user@example.com"
if "profile_password" not in st.session_state:
    st.session_state.profile_password = "changeme123"  # placeholder — replace with real auth


def save_name():
    st.session_state.profile_first_name = st.session_state.first_name_input
    st.session_state.profile_last_name = st.session_state.last_name_input
    st.toast("Name updated", icon="✅")


def change_password():
    current = st.session_state.get("current_password_input", "")
    new = st.session_state.get("new_password_input", "")
    confirm = st.session_state.get("confirm_password_input", "")

    if current != st.session_state.profile_password:
        st.session_state.password_error = "Current password is incorrect."
    elif not new:
        st.session_state.password_error = "New password can't be empty."
    elif new != confirm:
        st.session_state.password_error = "New password and confirmation don't match."
    else:
        st.session_state.profile_password = new
        st.session_state.password_error = None
        st.session_state.current_password_input = ""
        st.session_state.new_password_input = ""
        st.session_state.confirm_password_input = ""
        st.toast("Password changed", icon="✅")


if "password_error" not in st.session_state:
    st.session_state.password_error = None


initial = (st.session_state.profile_first_name or "U")[0].upper()

h_col1, h_col2 = st.columns([1, 10])
with h_col1:
    st.markdown(f"<div class='avatar-circle'>{initial}</div>", unsafe_allow_html=True)
with h_col2:
    st.markdown(
        "<div class='greeting' style='margin-top:14px;'>Profile</div>",
        unsafe_allow_html=True
    )

st.markdown("<div class='profile-card'>", unsafe_allow_html=True)


st.markdown("<div class='field-label'>name</div>", unsafe_allow_html=True)
n_col1, n_col2 = st.columns(2)
with n_col1:
    st.text_input(
        "First name",
        value=st.session_state.profile_first_name,
        key="first_name_input",
        placeholder="first name",
        label_visibility="collapsed",
    )
with n_col2:
    st.text_input(
        "Last name",
        value=st.session_state.profile_last_name,
        key="last_name_input",
        placeholder="last name",
        label_visibility="collapsed",
    )

st.markdown("<div class='save-btn'>", unsafe_allow_html=True)
st.button("Save name", key="save_name_btn", on_click=save_name)
st.markdown("</div>", unsafe_allow_html=True)


st.markdown("<div class='field-label'>password</div>", unsafe_allow_html=True)
st.text_input(
    "Current password",
    type="password",
    key="current_password_input",
    placeholder="current password",
    label_visibility="collapsed",
)
st.text_input(
    "New password",
    type="password",
    key="new_password_input",
    placeholder="new password",
    label_visibility="collapsed",
)

p_col1, p_col2 = st.columns([2, 1])
with p_col1:
    st.text_input(
        "Confirm new password",
        type="password",
        key="confirm_password_input",
        placeholder="confirm new password",
        label_visibility="collapsed",
    )
with p_col2:
    st.markdown("<div class='save-btn'>", unsafe_allow_html=True)
    st.button("change", key="change_password_btn", on_click=change_password, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

if st.session_state.password_error:
    st.error(st.session_state.password_error)


st.markdown("<div class='field-label'>email</div>", unsafe_allow_html=True)
st.text_input(
    "Email",
    value=st.session_state.profile_email,
    key="email_display",
    disabled=True,
    label_visibility="collapsed",
)

st.markdown("</div>", unsafe_allow_html=True)
st.write("")