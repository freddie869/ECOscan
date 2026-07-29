import streamlit as st
import random

st.set_page_config(
    page_title="EcoScan - Forgot Password",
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
[data-testid="stSidebarNav"] {display: none;}
[data-testid="stToolbar"] {visibility: hidden;}
header {background: transparent;}

.auth-title {
    font-size: 24px;
    font-weight: 700;
    color: #2E2A5E;
    text-align: center;
    margin-bottom: 4px;
}
.auth-sub {
    font-size: 14px;
    color: #8B8BA7;
    text-align: center;
    margin-bottom: 24px;
}


.step-row {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 10px;
    margin-bottom: 26px;
}
.step-dot {
    width: 30px;
    height: 30px;
    border-radius: 50%;
    border: 2px solid #D8DAF0;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 13px;
    font-weight: 700;
    color: #8B8BA7;
    background: white;
}
.step-dot.active {
    background: linear-gradient(135deg, #4C46B6, #2E2A5E);
    border-color: transparent;
    color: white;
}
.step-dot.done {
    background: #E0E7FF;
    border-color: #B8C2F8;
    color: #5A67D8;
}
.step-line {
    width: 40px;
    height: 2px;
    background: #D8DAF0;
}


.auth-card {
    background: white;
    border-radius: 20px;
    padding: 32px 36px;
    box-shadow: 0 10px 30px rgba(46,42,94,0.10);
    max-width: 460px;
    margin: 0 auto;
}

.field-label {
    font-size: 13px;
    font-weight: 700;
    color: #2E2A5E;
    margin: 14px 0 6px 0;
}

div[data-testid="stTextInput"] input {
    border-radius: 12px !important;
    border: 1.5px solid #D8DAF0 !important;
    padding: 10px 14px !important;
    background: #FBFBFF !important;
    color: #2E2A5E !important;
    font-weight: 500 !important;
}

.primary-btn button {
    background: linear-gradient(135deg, #4C46B6, #2E2A5E) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    font-weight: 700 !important;
    width: 100% !important;
    padding: 10px 0 !important;
    margin-top: 14px !important;
}
.link-btn button {
    background: none !important;
    color: #5A67D8 !important;
    border: none !important;
    font-weight: 600 !important;
    font-size: 13px !important;
}
</style>
""", unsafe_allow_html=True)


if "fp_step" not in st.session_state:
    st.session_state.fp_step = 1  
if "fp_email" not in st.session_state:
    st.session_state.fp_email = ""
if "fp_code_sent" not in st.session_state:
    st.session_state.fp_code_sent = None
if "fp_error" not in st.session_state:
    st.session_state.fp_error = None


if "profile_password" not in st.session_state:
    st.session_state.profile_password = "changeme123"
if "profile_email" not in st.session_state:
    st.session_state.profile_email = "user@example.com"


def send_code():
    email = st.session_state.get("fp_email_input", "").strip()
    if not email or "@" not in email:
        st.session_state.fp_error = "Enter a valid email address."
        return
    st.session_state.fp_email = email
    
    st.session_state.fp_code_sent = f"{random.randint(0, 999999):06d}"
    st.session_state.fp_error = None
    st.session_state.fp_step = 2
    st.toast(f"Code sent to {email} (demo code: {st.session_state.fp_code_sent})", icon="📩")


def verify_code():
    entered = st.session_state.get("fp_code_input", "").strip()
    if entered != st.session_state.fp_code_sent:
        st.session_state.fp_error = "Incorrect code. Please try again."
        return
    st.session_state.fp_error = None
    st.session_state.fp_step = 3


def resend_code():
    st.session_state.fp_code_sent = f"{random.randint(0, 999999):06d}"
    st.toast(f"New code sent (demo code: {st.session_state.fp_code_sent})", icon="📩")


def reset_password():
    new_pw = st.session_state.get("fp_new_password_input", "")
    confirm_pw = st.session_state.get("fp_confirm_password_input", "")
    if not new_pw:
        st.session_state.fp_error = "New password can't be empty."
        return
    if new_pw != confirm_pw:
        st.session_state.fp_error = "Passwords don't match."
        return
    st.session_state.profile_password = new_pw
    st.session_state.fp_error = None
    st.session_state.fp_step = 4


def start_over():
    st.session_state.fp_step = 1
    st.session_state.fp_code_sent = None
    st.session_state.fp_error = None



st.write("")
st.markdown("<div class='auth-title'>Forgot Password</div>", unsafe_allow_html=True)
st.markdown(
    "<div class='auth-sub'>Verify your email and set a new password</div>",
    unsafe_allow_html=True
)


def dot_class(n):
    if st.session_state.fp_step > n:
        return "step-dot done"
    if st.session_state.fp_step == n:
        return "step-dot active"
    return "step-dot"

st.markdown(f"""
<div class='step-row'>
    <div class='{dot_class(1)}'>1</div>
    <div class='step-line'></div>
    <div class='{dot_class(2)}'>2</div>
    <div class='step-line'></div>
    <div class='{dot_class(3)}'>3</div>
</div>
""", unsafe_allow_html=True)

st.markdown("<div class='auth-card'>", unsafe_allow_html=True)


if st.session_state.fp_step == 1:
    st.markdown("<div class='field-label'>email</div>", unsafe_allow_html=True)
    st.text_input(
        "Email",
        value=st.session_state.fp_email,
        key="fp_email_input",
        placeholder="you@example.com",
        label_visibility="collapsed",
    )
    st.markdown("<div class='primary-btn'>", unsafe_allow_html=True)
    st.button("Send code", key="send_code_btn", on_click=send_code, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

elif st.session_state.fp_step == 2:
    st.markdown(
        f"<div class='field-label'>code sent to {st.session_state.fp_email}</div>",
        unsafe_allow_html=True
    )
    st.text_input(
        "Code",
        key="fp_code_input",
        placeholder="6-digit code",
        label_visibility="collapsed",
    )
    st.markdown("<div class='primary-btn'>", unsafe_allow_html=True)
    st.button("Verify code", key="verify_code_btn", on_click=verify_code, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

    r_col1, r_col2 = st.columns([1, 1])
    with r_col1:
        st.markdown("<div class='link-btn'>", unsafe_allow_html=True)
        st.button("Resend code", key="resend_code_btn", on_click=resend_code)
        st.markdown("</div>", unsafe_allow_html=True)
    with r_col2:
        st.markdown("<div class='link-btn'>", unsafe_allow_html=True)
        st.button("Use a different email", key="change_email_btn", on_click=start_over)
        st.markdown("</div>", unsafe_allow_html=True)

elif st.session_state.fp_step == 3:
    st.markdown("<div class='field-label'>new password</div>", unsafe_allow_html=True)
    st.text_input(
        "New password",
        type="password",
        key="fp_new_password_input",
        placeholder="new password",
        label_visibility="collapsed",
    )
    st.markdown("<div class='field-label'>confirm new password</div>", unsafe_allow_html=True)
    st.text_input(
        "Confirm new password",
        type="password",
        key="fp_confirm_password_input",
        placeholder="confirm new password",
        label_visibility="collapsed",
    )
    st.markdown("<div class='primary-btn'>", unsafe_allow_html=True)
    st.button("Reset password", key="reset_password_btn", on_click=reset_password, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)


elif st.session_state.fp_step == 4:
    st.success("Your password has been reset. You can now log in with your new password.")
    st.markdown("<div class='primary-btn'>", unsafe_allow_html=True)
    if st.button("Back to login", key="back_to_login_btn", use_container_width=True):
        try:
            st.switch_page("home.py")
        except Exception:
            start_over()
    st.markdown("</div>", unsafe_allow_html=True)

if st.session_state.fp_error:
    st.error(st.session_state.fp_error)

st.markdown("</div>", unsafe_allow_html=True)