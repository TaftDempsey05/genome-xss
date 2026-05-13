from flask import Flask, request, make_response

app = Flask(__name__)

comments = []

FLAG = "FLAG{XSS_SESSION_TAKEOVER}"


# -----------------------------------
# Main Portal Page
# -----------------------------------
@app.route("/", methods=["GET", "POST"])
def portal():

    # ---------------- LOGIN ----------------
    if request.method == "POST" and "username" in request.form:
        username = request.form["username"]
        password = request.form["password"]

        if username == "admin" and password == "admin123":
            resp = make_response(build_page(username))
            resp.set_cookie("session", "admin")
            return resp

        elif username == "user" and password == "password":
            resp = make_response(build_page(username))
            resp.set_cookie("session", "user")
            return resp

    # ---------------- COMMENTS ----------------
    if request.method == "POST" and "comment" in request.form:
        comments.append(request.form["comment"])

    current_user = request.cookies.get("session", "Guest")

    return build_page(current_user)


# -----------------------------------
# Build Styled HTML Page
# -----------------------------------
def build_page(user):

    page = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Genome Research Portal</title>

        <style>
            body {{
                margin: 0;
                padding: 0;
                font-family: Arial, sans-serif;
                background: linear-gradient(135deg, #07111f, #10253f);
                color: white;
            }}

            .container {{
                width: 90%;
                max-width: 900px;
                margin: 40px auto;
                background: rgba(255,255,255,0.06);
                border-radius: 18px;
                padding: 30px;
                box-shadow: 0 0 25px rgba(0,0,0,0.4);
                backdrop-filter: blur(10px);
            }}

            h1 {{
                text-align: center;
                color: #66ffcc;
                margin-bottom: 10px;
            }}

            .subtitle {{
                text-align: center;
                color: #c7d7e5;
                margin-bottom: 35px;
            }}

            .section {{
                background: rgba(255,255,255,0.05);
                padding: 20px;
                border-radius: 14px;
                margin-bottom: 25px;
            }}

            h2 {{
                margin-top: 0;
                color: #7fd4ff;
            }}

            input {{
                width: 100%;
                padding: 12px;
                margin-top: 10px;
                margin-bottom: 15px;
                border: none;
                border-radius: 10px;
                background: #e8eef5;
                font-size: 15px;
                box-sizing: border-box;
            }}

            button {{
                background: linear-gradient(90deg, #3b82f6, #06b6d4);
                color: white;
                border: none;
                padding: 12px 18px;
                border-radius: 10px;
                cursor: pointer;
                font-size: 15px;
                transition: 0.2s;
            }}

            button:hover {{
                transform: scale(1.03);
                opacity: 0.95;
            }}

            .comment-box {{
                background: rgba(255,255,255,0.08);
                padding: 15px;
                border-radius: 12px;
                margin-top: 15px;
                border-left: 4px solid #66ffcc;
            }}

            .user-label {{
                color: #66ffcc;
                font-weight: bold;
                margin-bottom: 6px;
            }}

            .footer {{
                text-align: center;
                margin-top: 25px;
                color: #9eb4c9;
                font-size: 14px;
            }}

            .status {{
                background: rgba(102,255,204,0.12);
                padding: 12px;
                border-radius: 10px;
                margin-bottom: 20px;
                color: #9fffdc;
            }}
        </style>
    </head>

    <body>

        <div class="container">

            <h1>🧬 Genome Research Portal</h1>
            <p class="subtitle">Internal Collaboration & Research Platform</p>

            <div class="status">
                Logged in as: <strong>{user}</strong>
            </div>

            <div class="section">
                <h2>Research Login</h2>

                <form method="POST">
                    <input name="username" placeholder="Username">
                    <input name="password" type="password" placeholder="Password">
                    <button type="submit">Login</button>
                </form>
            </div>

            <div class="section">
                <h2>Research Comments</h2>

    """

    # 🚨 Vulnerable rendering (Stored XSS)
    for c in comments:
        page += f"""
        <div class="comment-box">
            <div class="user-label">Researcher</div>
            <div>{c}</div>
        </div>
        """

    page += """

                <form method="POST">
                    <input name="comment" placeholder="Share research notes or findings...">
                    <button type="submit">Post Comment</button>
                </form>
            </div>

            <div class="footer">
                Genome Research Systems • Secure Internal Access
            </div>

        </div>

    </body>
    </html>
    """

    return page


# -----------------------------------
# Admin Flag
# -----------------------------------
@app.route("/admin")
def admin():
    if request.cookies.get("session") == "admin":
        return f"<h1 style='font-family:Arial;'>🚩 {FLAG}</h1>"

    return "Access denied"


if __name__ == "__main__":
    app.run(debug=True, port=5001)


