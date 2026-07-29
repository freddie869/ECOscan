'''import streamlit as st
import mysql.connector 
from datetime import timedelta, datetime, date  # Functions to work with dates and times.
import os  # Provides functions for interacting with the operating system, such as file paths and environment variables.
##from werkzeug.security import generate_password_hash, check_password_hash  # Tools for safely hashing passwords and verifying them during login (security best practices).
import re  # Regular expressions for pattern matching and validation
import json # To work with JSON data (for saving, loading, and processing structured information).
import random  # To generate random numbers or choices (useful for things like verification codes or random questions).

db = mysql.connector.connect(  # Establish a connection to the database
        host="localhost",  # Database server host
        user="root",  # Database username
        password="IRONman1234!",  # Database password
        database="vela_clothes"  # The database to use
    )


st.set_page_config(
    page_title="EcoScan",
    page_icon="🌱",
    layout="centered"
)

if st.session_state.get("logged_in", False):
    st.switch_page("pages/home.py")
else:
    st.switch_page("pages/login.py")'''


'''import streamlit as st
import mysql.connector
import hashlib
from datetime import datetime
import sys

st.write(sys.executable)

@st.cache_resource
def _create_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="IRONman1234!",
        database="vela_clothes"
    )


def get_connection():
    """
    Returns a live MySQL connection. The connection itself is cached (so we're
    not reconnecting on every rerun), but this wrapper runs every time it's
    called and checks the cached connection is still alive, reconnecting if
    MySQL closed it (idle timeout, network blip, server restart, etc.).
    """
    conn = _create_connection()
    try:
        conn.ping(reconnect=True, attempts=3, delay=1)
    except mysql.connector.Error:
        # Cached connection is unrecoverable — clear it and open a fresh one
        _create_connection.clear()
        conn = _create_connection()
    return conn


def hash_password(plain_password: str) -> str:
    # Simple, dependency-free hash. For production use bcrypt/argon2 instead.
    return hashlib.sha256(plain_password.encode("utf-8")).hexdigest()


def insert_user(first_name, surname, email, password, points=0, carbon_footprint=0):
    """
    Called from signup.py (or anywhere else) with the raw form data.
    This is the one place that actually talks to the database.
    Raises mysql.connector.Error on failure so the caller can show a message.
    """
    conn = get_connection()
    cursor = conn.cursor()

    hashed_pw = hash_password(password)
    created_at = datetime.now()

    cursor.execute(
        """
        INSERT INTO Users (
            first_name,
            last_name,
            email,
            password,
            points,
            carbon_footprint,
            created_at
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """,
        (first_name, surname, email, hashed_pw, points, carbon_footprint, created_at)
    )

    conn.commit()
    cursor.close()


def check_login(email, password):
    """
    Returns the user's row (as a dict) if email/password match, else None.
    Handy for login.py to reuse the same connection/hashing logic.
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    hashed_pw = hash_password(password)

    cursor.execute(
        "SELECT * FROM Users WHERE email = %s AND password = %s",
        (email, hashed_pw)
    )
    user = cursor.fetchone()
    cursor.close()
    return user


def _route():
    """Entry-point behavior: only runs when app.py is launched directly by Streamlit,
    not when other pages import functions from this file."""
    st.set_page_config(
        page_title="EcoScan",
        page_icon="🌱",
        layout="centered"
    )

    if st.session_state.get("logged_in", False):
        st.switch_page("pages/home.py")
    else:
        st.switch_page("pages/login.py")


if __name__ == "__main__":
    _route()'''


import streamlit as st

st.set_page_config(
    page_title="EcoScan",
    page_icon="🌱",
    layout="centered"
)

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user_id" not in st.session_state:
    st.session_state.user_id = None

if "user" not in st.session_state:
    st.session_state.user = None