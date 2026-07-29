import mysql.connector
import hashlib
from datetime import datetime


def get_connection():
    """
    Creates and returns a new MySQL connection.
    """
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="IRONman1234!",
        database="vela_clothes"
    )


def hash_password(password):
    """
    Hashes a password using SHA-256.
    """
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def insert_user(first_name, last_name, email, password,
                points=0, carbon_footprint=0):
    """
    Inserts a new user into the Users table.
    """

    conn = get_connection()
    cursor = conn.cursor()

    hashed_password = hash_password(password)

    cursor.execute(
        """
        INSERT INTO Users
        (first_name, last_name, email, password, points, carbon_footprint, created_at)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """,
        (
            first_name,
            last_name,
            email,
            hashed_password,
            points,
            carbon_footprint,
            datetime.now()
        )
    )

    conn.commit()

    cursor.close()
    conn.close()


def check_login(email, password):
    """
    Checks if the user's email and password are correct.
    Returns the user if found, otherwise None.
    """

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    hashed_password = hash_password(password)

    cursor.execute(
        """
        SELECT *
        FROM Users
        WHERE email = %s
        AND password = %s
        """,
        (email, hashed_password)
    )

    user = cursor.fetchone()

    cursor.close()
    conn.close()

    return user


def get_user_by_id(user_id):
    """
    Returns a user by their ID.
    """

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM Users WHERE user_id = %s",
        (user_id,)
    )

    user = cursor.fetchone()

    cursor.close()
    conn.close()

    return user