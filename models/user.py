from flask_login import UserMixin

from models import users_collection


class User(UserMixin):

    def __init__(
        self,
        user_id,
        username,
        email,
        password,
        role="user"
    ):

        self.id = str(user_id)
        self.username = username
        self.email = email
        self.password = password
        self.role = role

    @staticmethod
    def get_by_id(user_id):

        user = users_collection.find_one({
            "_id": user_id
        })

        if not user:

            from bson.objectid import ObjectId

            try:
                user = users_collection.find_one({
                    "_id": ObjectId(user_id)
                })
            except Exception:
                return None

        if not user:
            return None

        return User(
            user["_id"],
            user["username"],
            user["email"],
            user["password"],
            user.get("role", "user")
        )

    @staticmethod
    def get_by_email(email):

        user = users_collection.find_one({
            "email": email
        })

        if not user:
            return None

        return User(
            user["_id"],
            user["username"],
            user["email"],
            user["password"],
            user.get("role", "user")
        )