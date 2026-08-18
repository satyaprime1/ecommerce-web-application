from flask import (
    Blueprint,
    request,
    redirect,
    url_for,
    render_template,
    flash
)

from flask_login import (
    login_user,
    logout_user,
    login_required
)

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from models import users_collection
from models.user import User


auth = Blueprint(
    "auth",
    __name__,
    url_prefix="/auth"
)


@auth.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]

        password = request.form["password"]

        user = User.get_by_email(email)

        if user and check_password_hash(
            user.password,
            password
        ):

            login_user(user)

            return redirect(
                url_for("products.list_products")
            )

        flash(
            "Invalid email or password",
            "danger"
        )

    return render_template("login.html")


@auth.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]

        email = request.form["email"]

        password = request.form["password"]

        existing = users_collection.find_one({

            "$or": [
                {"email": email},
                {"username": username}
            ]

        })

        if existing:

            flash(
                "Username or email already exists",
                "danger"
            )

            return render_template(
                "register.html"
            )

        users_collection.insert_one({

            "username": username,

            "email": email,

            "password": generate_password_hash(
                password
            ),

            "role": "user"
        })

        flash(
            "Registration successful. Please login.",
            "success"
        )

        return redirect(
            url_for("auth.login")
        )

    return render_template(
        "register.html"
    )


@auth.route("/logout")
@login_required
def logout():

    logout_user()

    return redirect(
        url_for("products.list_products")
    )