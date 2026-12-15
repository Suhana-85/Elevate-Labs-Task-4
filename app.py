"""Task 4: REST API with Flask - in-memory user management."""
from flask import Flask, jsonify, request

app = Flask(__name__)

# In-memory "database": {id: {"id": int, "name": str, "email": str}}
users = {
    1: {"id": 1, "name": "Alice", "email": "alice@example.com"},
    2: {"id": 2, "name": "Bob", "email": "bob@example.com"},
}
next_id = 3


def validate(data, require_all=True):
    """Return an error message if the payload is invalid, else None."""
    if not isinstance(data, dict):
        return "Request body must be a JSON object"
    fields = ("name", "email")
    if require_all:
        missing = [f for f in fields if not data.get(f)]
        if missing:
            return f"Missing required field(s): {', '.join(missing)}"
    for f in fields:
        if f in data and (not isinstance(data[f], str) or not data[f].strip()):
            return f"'{f}' must be a non-empty string"
    if "email" in data and "@" not in data["email"]:
        return "'email' is not valid"
    return None


def email_taken(email, exclude_id=None):
    return any(
        u["email"].lower() == email.lower() and u["id"] != exclude_id
        for u in users.values()
    )


@app.route("/")
def home():
    return jsonify(message="User API is running", endpoints=["/users", "/users/<id>"])


# READ all
@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(list(users.values())), 200


# READ one
@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    user = users.get(user_id)
    if user is None:
        return jsonify(error="User not found"), 404
    return jsonify(user), 200


# CREATE
@app.route("/users", methods=["POST"])
def create_user():
    global next_id
    data = request.get_json(silent=True)
    error = validate(data)
    if error:
        return jsonify(error=error), 400
    if email_taken(data["email"]):
        return jsonify(error="Email already exists"), 409
    user = {"id": next_id, "name": data["name"].strip(), "email": data["email"].strip()}
    users[next_id] = user
    next_id += 1
    return jsonify(user), 201


# UPDATE (full replace)
@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    if user_id not in users:
        return jsonify(error="User not found"), 404
    data = request.get_json(silent=True)
    error = validate(data)
    if error:
        return jsonify(error=error), 400
    if email_taken(data["email"], exclude_id=user_id):
        return jsonify(error="Email already exists"), 409
    users[user_id].update(name=data["name"].strip(), email=data["email"].strip())
    return jsonify(users[user_id]), 200


# DELETE
@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    if user_id not in users:
        return jsonify(error="User not found"), 404
    deleted = users.pop(user_id)
    return jsonify(message="User deleted", user=deleted), 200


@app.errorhandler(404)
def not_found(_):
    return jsonify(error="Resource not found"), 404


@app.errorhandler(405)
def method_not_allowed(_):
    return jsonify(error="Method not allowed"), 405


if __name__ == "__main__":
    app.run(debug=True)
