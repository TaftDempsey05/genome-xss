from flask import Flask, request, make_response, render_template_string

app = Flask(__name__)

comments = []

FLAG = "FLAG{XSS_SESSION_TAKEOVER}"

# Login Page
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username == "admin" and password == "admin123":
            resp = make_response("Logged in as admin")
            resp.set_cookie("session", "admin")
            return resp

        return "Invalid login"

    return render_template_string("""
        <h2>Login</h2>
        <form method="POST">
            <input name="username" placeholder="username">
            <input name="password" type="password" placeholder="password">
            <button>Login</button>
        </form>
    """)

# Comment Page
@app.route("/comments", methods=["GET", "POST"])
def comments_page():
    if request.method == "POST":
        comments.append(request.form["text"])  # Vulnerable to XSS

    page = "<h1>Comments</h1>"

    for c in comments:
        page += f"<p>{c}</p>"  # Vulnerable to XSS

    page += """
        <form method="POST">
            <input name="text" placeholder="write comment">
            <button>Post</button>
        </form>
    """

    return page

# Admin Page
@app.route("/admin")
def admin():
    if request.cookies.get("session") == "admin":
        return f"SECRET FLAG: {FLAG}"
    return "Access Denied"

if __name__ == "__main__":
    app.run(debug=True, port=5001)
