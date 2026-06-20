from flask import Flask, render_template, request

app = Flask(__name__)

USERNAME = "admin"
PASSWORD = "Shannu@123"


@app.route("/", methods=["GET", "POST"])
def login():
    error = None

    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username == USERNAME and password == PASSWORD:
            return render_template(
                "dashboard.html",
                username=username
            )
        else:
            error = "Invalid Username or Password"

    return render_template("login.html", error=error)


if __name__ == "__main__":
    app.run(debug=True)