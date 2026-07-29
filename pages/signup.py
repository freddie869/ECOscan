

import streamlit as st
import mysql.connector
from datetime import datetime
from database import insert_user

st.set_page_config(
    page_title="EcoScan - Sign Up",
    page_icon="p",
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
    margin-bottom: 30px;
}

.signup-btn button {
    width: 100%;
    border-radius: 25px;
    height: 50px;
    background-color: #B8C2F8;
    color: white;
    font-size: 18px;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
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
""", unsafe_allow_html=True)

st.markdown("""
<style>


label {
    color: #2E2A5E !important;
    font-weight: 500;
}


input::placeholder {
    color: #8B8BA7 !important;
    opacity: 1 !important;
}


input {
    color: white !important;
}

</style>
""", unsafe_allow_html=True)

st.markdown(
    "<div class='main-title'>Create Account</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='subtitle'>Join EcoScan and start your sustainability journey.</div>",
    unsafe_allow_html=True
)

first_name = st.text_input(
    "First Name",
    placeholder="Enter your first name"
)

surname = st.text_input(
    "Surname",
    placeholder="Enter your surname"
)

email = st.text_input(
    "Email",
    placeholder="Enter your email"
)

password = st.text_input(
    "Password",
    type="password",
    placeholder="Create a password"
)

confirm_password = st.text_input(
    "Confirm Password",
    type="password",
    placeholder="Confirm your password"
)


points = 0
carbon_footprint = 0
created_at = datetime.now()

st.markdown("<div class='signup-btn'>", unsafe_allow_html=True)

if st.button("Create Account", use_container_width=True):

    if not first_name or not surname or not email or not password or not confirm_password:
        st.error("Please fill in all fields.")

    elif password != confirm_password:
        st.error("Passwords do not match.")

    else:
        try:
            insert_user(
                first_name=first_name,
                last_name=surname,
                email=email,
                password=password,
                points=points,
                carbon_footprint=carbon_footprint,
            )

            st.success("Account created! Redirecting to login...")
            st.session_state["logged_in"] = False
            st.switch_page("pages/login.py")

        except mysql.connector.errors.IntegrityError:
             #if email is a UNIQUE column and it's already taken
            st.error("An account with that email already exists.")

        except mysql.connector.Error as err:
            st.error(f"Database error: {err}")

st.markdown("</div>", unsafe_allow_html=True)

st.markdown("""
<p style='text-align:center;color:#666;'>
    Already have an account?
    <a href="/login" target="_self" style="color:#5A67D8; text-decoration:none; font-weight:600;">
        Login
    </a>
</p>
""", unsafe_allow_html=True)