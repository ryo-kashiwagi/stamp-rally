import sqlite3
from flask import Flask, render_template, url_for, redirect, request, session

app = Flask(__name__)
app.secret_key = "test_session"

def get_db_connection():
    conn = sqlite3.connect('db/stamprally.db')
    conn.row_factory = sqlite3.Row
    return conn

### 認証部分#####
# @app.before_request
# def check_login():
#     allow = ["login_page", "signup_page"]

#     if request.endpoint not in allow and "user-id" not in session:
#         return redirect(url_for("login_page", next=request.path))
#################

@app.route("/login", methods=['GET', 'POST'])
def login_page():
    if request.method == 'POST':
        conn = get_db_connection()
        users = conn.execute(f"select * from users;")
        try:
            password = dict(users)[request.form["user-id"]]
            if password == request.form["password"]:
                session["user-id"] = request.form["user-id"]
                conn.close()
                return redirect(url_for("dashboard"))
            else:
                conn.close()
                return render_template("login_page/index.html", msg="IDまたはパスワードが異なります")

        except KeyError:
            conn.close()
            return render_template("login_page/index.html", msg="IDまたはパスワードが異なります")

    return render_template("login_page/index.html")

@app.route("/signup", methods=['GET', 'POST'])
def signup_page():
    if request.method == 'POST':
        conn = get_db_connection()
        id_list = conn.execute(f"select * from users where id='{request.form["user-id"]}';").fetchall()
        if len(id_list) < 1:
            conn.execute(f"insert into users ('id', 'password') values (?, ?)", (request.form["user-id"], request.form["password"]))

            id_list = conn.execute(f"select * from users;").fetchall()
            conn.commit()
            conn.close()
            for key in dict(id_list).keys():
                print(f"{key} {dict(id_list)[key]}")

            return redirect(url_for("login_page"))

        conn.close()

    return render_template("signup_page/index.html")

@app.route("/dashboard", methods=["GET"])
def dashboard():
    return render_template("dashboard/index.html")

@app.route("/camera")
def camera_page():
    return render_template("camera_page/index.html")

@app.route("/gallery")
def gallery_page():
    return render_template("gallery_page/index.html")