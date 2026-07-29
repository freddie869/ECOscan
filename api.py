from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector

from database import insert_user, check_login, get_user_by_id

app = Flask(__name__)
CORS(app)



# Home


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "EcoScan API is running!"
    })



# Register


@app.route("/register", methods=["POST"])
def register():

    data = request.get_json()

    try:
        insert_user(
            data["first_name"],
            data["last_name"],
            data["email"],
            data["password"]
        )

        return jsonify({
            "success": True,
            "message": "User registered successfully."
        }), 201

    except mysql.connector.Error as e:
        return jsonify({
            "success": False,
            "message": str(e)
        }), 400



# Login


@app.route("/login", methods=["POST"])
def login():

    data = request.get_json()

    user = check_login(
        data["email"],
        data["password"]
    )

    if user:

        return jsonify({
            "success": True,
            "user": user
        }), 200

    return jsonify({
        "success": False,
        "message": "Invalid email or password."
    }), 401



# Get User Profile


@app.route("/user/<int:user_id>", methods=["GET"])
def get_user(user_id):

    user = get_user_by_id(user_id)

    if user:
        return jsonify(user), 200

    return jsonify({
        "message": "User not found."
    }), 404



# Start API


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )