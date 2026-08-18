from flask import (
    Blueprint,
    render_template,
    redirect,
    url_for
)

from flask_login import (
    login_required,
    current_user
)

from models import products_collection
from models.cart import (
    get_cart,
    clear_cart
)

from models.order import (
    create_order,
    get_user_orders,
    get_all_orders
)

from bson.objectid import ObjectId


orders = Blueprint(
    "orders",
    __name__,
    url_prefix="/orders"
)


@orders.route("/checkout")
@login_required
def checkout():

    cart_items = get_cart(
        current_user.id
    )

    items = []

    total = 0

    for item in cart_items:

        product = products_collection.find_one({

            "_id": ObjectId(
                item["product_id"]
            )

        })

        if product:

            subtotal = (
                product["price"]
                * item["quantity"]
            )

            total += subtotal

            items.append({

                "product_id": str(
                    product["_id"]
                ),

                "name": product["name"],

                "price": product["price"],

                "quantity": item["quantity"],

                "subtotal": subtotal
            })

    return render_template(
        "checkout.html",
        items=items,
        total=total
    )


@orders.route(
    "/place",
    methods=["POST"]
)
@login_required
def place_order():

    cart_items = get_cart(
        current_user.id
    )

    items = []

    total = 0

    for item in cart_items:

        product = products_collection.find_one({

            "_id": ObjectId(
                item["product_id"]
            )

        })

        if product:

            subtotal = (
                product["price"]
                * item["quantity"]
            )

            total += subtotal

            items.append({

                "product_id": str(
                    product["_id"]
                ),

                "name": product["name"],

                "price": product["price"],

                "quantity": item["quantity"]
            })

    if not items:

        return redirect(
            url_for("cart.view_cart")
        )

    create_order(
        current_user.id,
        items,
        total
    )

    clear_cart(
        current_user.id
    )

    return redirect(
        url_for("orders.my_orders")
    )


@orders.route("/")
@login_required
def my_orders():

    order_list = get_user_orders(
        current_user.id
    )

    return render_template(
        "orders.html",
        orders=order_list
    )