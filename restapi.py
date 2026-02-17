
# USER MANAGEMENT REST API – FLASK


from flask import Flask, jsonify, request
from datetime import datetime

app = Flask(__name__)


users = {}
next_user_id = 1



def api_response(success=True, message="", data=None, status=200):
    return jsonify({
        "success": success,
        "message": message,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "data": data
    }), status



@app.route("/", methods=["GET"])
def home():
    return api_response(
        message="Welcome to User Management REST API 🚀",
        data={
            "GET /users": "Fetch all users",
            "GET /users/<id>": "Fetch a single user",
            "POST /users": "Create a new user",
            "PUT /users/<id>": "Update a user",
            "DELETE /users/<id>": "Delete a user"
        }
    )


@app.route("/users", methods=["GET"])
def get_users():
    return api_response(
        message="User list fetched successfully",
        data=list(users.values())
    )



@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    user = users.get(user_id)
    if not user:
        return api_response(
            success=False,
            message="User not found ❌",
            status=404
        )
    return api_response(
        message="User fetched successfully",
        data=user
    )



@app.route("/users", methods=["POST"])
def create_user():
    global next_user_id
    data = request.json

    if not data or "name" not in data or "email" not in data:
        return api_response(
            success=False,
            message="Invalid input ❌ (name & email required)",
            status=400
        )

    user = {
        "id": next_user_id,
        "name": data["name"],
        "email": data["email"],
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    users[next_user_id] = user
    next_user_id += 1

    return api_response(
        message="User created successfully ✅",
        data=user,
        status=201
    )



@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    user = users.get(user_id)
    if not user:
        return api_response(
            success=False,
            message="User not found ❌",
            status=404
        )

    data = request.json
    user["name"] = data.get("name", user["name"])
    user["email"] = data.get("email", user["email"])
    user["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    return api_response(
        message="User updated successfully 🔄",
        data=user
    )



@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    user = users.pop(user_id, None)
    if not user:
        return api_response(
            success=False,
            message="User not found ❌",
            status=404
        )

    return api_response(
        message="User deleted successfully 🗑️",
        data=user
    )



if __name__ == "__main__":
    print("\n" + "=" * 55)
    print("🚀 USER MANAGEMENT REST API".center(55))
    print("=" * 55)
    print("📍 Running at: http://127.0.0.1:5000")
    print("🛠️  Mode: Development\n")
    app.run(debug=True)