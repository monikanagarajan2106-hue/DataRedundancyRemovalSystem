from flask import Flask, render_template, request
from database import add_user, get_users

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    message = ""

    if request.method == "POST":

        name = request.form["name"].strip()
        email = request.form["email"].strip().lower()
        phone = request.form["phone"].strip()

        if not name:
            message = "Please enter your name."

        elif "@" not in email or "." not in email:
            message = "Please enter a valid email address."

        elif not phone.isdigit() or len(phone) != 10:
            message = "Phone number must contain exactly 10 digits."

        else:
            message = add_user(name, email, phone)

    users = get_users()

    return render_template(
        "index.html",
        message=message,
        users=users
    )


@app.route("/records")
def records():

    users = get_users()

    return render_template(
        "records.html",
        users=users
    )


if __name__ == "__main__":
    app.run(debug=True)