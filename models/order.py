from datetime import datetime

from models import orders_collection


def create_order(
    user_id,
    items,
    total
):

    order = {

        "user_id": user_id,

        "items": items,

        "total": float(total),

        "status": "Placed",

        "created_at": datetime.utcnow()
    }

    return orders_collection.insert_one(order)


def get_user_orders(user_id):

    return list(

        orders_collection.find({

            "user_id": user_id

        }).sort("_id", -1)

    )


def get_all_orders():

    return list(

        orders_collection.find().sort(
            "_id",
            -1
        )

    )