import streamlit as st
import requests

st.set_page_config(
    page_title="EcoScan",
    page_icon="yo",
    layout="centered"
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

.main-title {
    font-size: 42px;
    font-weight: 700;
    color: #2E2A5E;
    margin-bottom: 0px;
}

.subtitle {
    color: #8B8BA7;
    font-size: 18px;
    margin-bottom: 40px;
}

.login-btn button {
    width: 100%;
    border-radius: 25px;
    height: 50px;
    background-color: #B8C2F8;
    color: white;
    font-size: 18px;
}
div[data-testid="stButton"] button:hover {
    background-color: black;
    color: white;
</style>
""", unsafe_allow_html=True)

'''st.markdown("""
<style>
#MainMenu {
    visibility: hidden;
}

header {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

[data-testid="stSidebar"] {
    display: none;
}

[data-testid="collapsedControl"] {
    display: none;
}
</style>
""", unsafe_allow_html=True)'''

st.markdown("<div class='main-title'>Welcome !</div>",
            unsafe_allow_html=True)

st.markdown(
    "<div class='subtitle'>Sign in to continue your sustainability journey.</div>",
    unsafe_allow_html=True
)

email = st.text_input(
    "Email",
    placeholder="Enter your email"
)

password = st.text_input(
    "Password",
    type="password",
    placeholder="Enter your password"
)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <p style='color:#666;'>
        <a href="/forgotpassword" target="_self"
           style="color:#666; text-decoration:none;">
            Forgot Password?
        </a>
    </p>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style="text-align:right;">
        <a href="/signup" target="_self"
           style="color:#5A67D8; text-decoration:none; font-size:16px;">
            Sign Up
        </a>
    </div>
    """, unsafe_allow_html=True)
st.markdown("<div class='login-btn'>", unsafe_allow_html=True)

if st.button("Continue", use_container_width=True):

    if email == "" or password == "":
        st.error("Please enter your email and password.")

    else:

        try:

            response = requests.post(
                "http://127.0.0.1:5000/login",
                json={
                    "email": email,
                    "password": password
                }
            )

            if response.status_code == 200:

                data = response.json()

                st.session_state.logged_in = True
                st.session_state.user = data["user"]
                st.session_state.user_id = data["user"]["user_id"]

                st.success("Login successful!")

                st.switch_page("pages/home.py")

            else:

                st.error("Invalid email or password.")

        except requests.exceptions.ConnectionError:

            st.error("Cannot connect to the API. Make sure api.py is running.")

st.markdown("</div>", unsafe_allow_html=True)