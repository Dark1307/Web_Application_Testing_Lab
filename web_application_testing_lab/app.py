from flask import Flask, request, jsonify, render_template_string
import re

app = Flask(__name__)
app.config["JSON_SORT_KEYS"] = False

# In-memory demo data. This lab is intended for localhost testing only.
users = {
    1: {"id": 1, "name": "Demo User", "email": "demo@example.com"}
}
next_user_id = 2

PAGE = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Web Application Testing Lab</title>
  <style>
    body{font:16px Arial,sans-serif;max-width:850px;margin:40px auto;padding:0 18px;color:#222}
    section{border:1px solid #ddd;border-radius:10px;padding:18px;margin:18px 0}
    input{padding:9px;margin:5px 0;width:min(100%,360px);display:block}
    button{padding:9px 14px;margin-top:8px;cursor:pointer}
    pre{background:#f5f5f5;padding:12px;white-space:pre-wrap}
    .hint{color:#555;font-size:14px}
  </style>
</head>
<body>
<h1>Web Application Testing Lab</h1>
<p class="hint">A local practice application for functional, negative, validation and API testing.</p>
<section>
  <h2>Login workflow</h2>
  <form id="loginForm">
    <input name="email" type="email" placeholder="Email" required>
    <input name="password" type="password" placeholder="Password" required>
    <button>Test login</button>
  </form>
  <p class="hint">Demo credentials: tester@example.com / Test@123</p>
  <pre id="loginResult">Response will appear here.</pre>
</section>
<section>
  <h2>Create user (API)</h2>
  <form id="userForm">
    <input name="name" placeholder="Name" required>
    <input name="email" type="email" placeholder="Email" required>
    <button>Create user</button>
  </form>
  <pre id="userResult">Response will appear here.</pre>
</section>
<section>
  <h2>List users</h2>
  <button id="loadUsers">GET /api/users</button>
  <pre id="usersResult">Response will appear here.</pre>
</section>
<script>
async function showResponse(url, options, target) {
  const response = await fetch(url, options);
  const data = await response.json();
  document.querySelector(target).textContent =
    `HTTP ${response.status}\\n` + JSON.stringify(data, null, 2);
}
document.querySelector("#loginForm").addEventListener("submit", async e => {
  e.preventDefault();
  const form = new FormData(e.target);
  await showResponse("/api/login", {
    method:"POST", headers:{"Content-Type":"application/json"},
    body:JSON.stringify({email:form.get("email"), password:form.get("password")})
  }, "#loginResult");
});
document.querySelector("#userForm").addEventListener("submit", async e => {
  e.preventDefault();
  const form = new FormData(e.target);
  await showResponse("/api/users", {
    method:"POST", headers:{"Content-Type":"application/json"},
    body:JSON.stringify({name:form.get("name"), email:form.get("email")})
  }, "#userResult");
});
document.querySelector("#loadUsers").addEventListener("click", () =>
  showResponse("/api/users", {}, "#usersResult")
);
</script>
</body>
</html>
"""

def error(message, status):
    return jsonify({"success": False, "error": message}), status

def valid_email(value):
    return isinstance(value, str) and re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", value) is not None

@app.get("/")
def home():
    return render_template_string(PAGE)

@app.get("/health")
def health():
    return jsonify({"status": "ok", "service": "web-application-testing-lab"}), 200

@app.post("/api/login")
def login():
    if not request.is_json:
        return error("Content-Type must be application/json", 415)
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return error("A valid JSON object is required", 400)
    email, password = data.get("email"), data.get("password")
    if not email or not password:
        return error("Email and password are required", 400)
    if not valid_email(email):
        return error("Email format is invalid", 400)
    if email == "tester@example.com" and password == "Test@123":
        return jsonify({"success": True, "message": "Login successful", "user": {"email": email}}), 200
    return error("Invalid email or password", 401)

@app.get("/api/users")
def get_users():
    return jsonify({"success": True, "count": len(users), "users": list(users.values())}), 200

@app.post("/api/users")
def create_user():
    global next_user_id
    if not request.is_json:
        return error("Content-Type must be application/json", 415)
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return error("A valid JSON object is required", 400)
    name, email = data.get("name"), data.get("email")
    if not isinstance(name, str) or not name.strip():
        return error("Name is required", 400)
    if len(name.strip()) > 60:
        return error("Name must be 60 characters or fewer", 400)
    if not valid_email(email):
        return error("A valid email is required", 400)
    if any(u["email"].lower() == email.lower() for u in users.values()):
        return error("Email already exists", 409)
    user = {"id": next_user_id, "name": name.strip(), "email": email}
    users[next_user_id] = user
    next_user_id += 1
    return jsonify({"success": True, "message": "User created", "user": user}), 201

@app.get("/api/users/<int:user_id>")
def get_user(user_id):
    user = users.get(user_id)
    if not user:
        return error("User not found", 404)
    return jsonify({"success": True, "user": user}), 200

@app.delete("/api/users/<int:user_id>")
def delete_user(user_id):
    if user_id not in users:
        return error("User not found", 404)
    del users[user_id]
    return jsonify({"success": True, "message": "User deleted"}), 200

@app.errorhandler(404)
def not_found(_):
    return error("Endpoint not found", 404)

if __name__ == "__main__":
    # Debug is disabled and the app binds to localhost only.
    app.run(host="127.0.0.1", port=5000, debug=False)
