from flask import Flask
from flask_login import LoginManager
from flask_cors import CORS
from werkzeug.security import generate_password_hash

from config import Config
from models import users_collection
from models.user import User

from routes.auth import auth
from routes.products import products
from routes.cart import cart
from routes.orders import orders


app = Flask(__name__)
app.config.from_object(Config)

CORS(app)


# =========================
# LOGIN MANAGER
# =========================

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "auth.login"


@login_manager.user_loader
def load_user(user_id):
    return User.get_by_id(user_id)


# =========================
# BLUEPRINTS
# =========================

app.register_blueprint(auth)
app.register_blueprint(products)
app.register_blueprint(cart)
app.register_blueprint(orders)


# =========================
# CREATE ADMIN
# =========================

def create_admin():

    existing = users_collection.find_one({
        "email": "admin@example.com"
    })

    if not existing:

        users_collection.insert_one({
            "username": "admin",
            "email": "admin@example.com",
            "password": generate_password_hash("admin123"),
            "role": "admin"
        })

        print("Admin created")
        print("Email: admin@example.com")
        print("Password: admin123")


# =========================
# HOME
# =========================

@app.route("/")
def home():

    return """
    <h1>E-Commerce Application</h1>

    <a href="/products/">View Products</a>
    <br><br>

    <a href="/auth/login">Login</a>
    <br><br>

    <a href="/auth/register">Register</a>
    """


# =========================
# RUN
# =========================

if __name__ == "__main__":

    create_admin()

    app.run(debug=True)