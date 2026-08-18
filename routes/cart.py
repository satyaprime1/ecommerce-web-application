from flask import Blueprint, redirect, url_for, render_template, request
from flask_login import login_required, current_user

from models.cart import (
    get_cart,
    add_to_cart,
    update_cart_item,
    remove_from_cart,
    get_cart_total
)

from models.product import get_product


cart = Blueprint(
    "cart",
    __name__,
    url_prefix="/cart"
)


@cart.route("/")
@login_required
def view_cart():

    cart_data = get_cart(current_user.id)

    total = get_cart_total(cart_data)

    return render_template(
        "cart.html",
        cart=cart_data,
        total=total
    )


@cart.route("/add/<product_id>", methods=["POST"])
@login_required
def add(product_id):

    product = get_product(product_id)

    if not product:
        return "Product not found", 404

    quantity = int(
        request.form.get("quantity", 1)
    )

    if quantity < 1:
        quantity = 1

    if quantity > int(product.get("stock", 0)):
        return "Not enough stock", 400

    add_to_cart(
        current_user.id,
        product,
        quantity
    )

    return redirect(
        url_for("cart.view_cart")
    )


@cart.route("/update/<product_id>", methods=["POST"])
@login_required
def update(product_id):

    quantity = int(
        request.form.get("quantity", 1)
    )

    product = get_product(product_id)

    if not product:
        return "Product not found", 404

    if quantity > int(product.get("stock", 0)):
        return "Not enough stock", 400

    update_cart_item(
        current_user.id,
        product_id,
        quantity
    )

    return redirect(
        url_for("cart.view_cart")
    )


@cart.route("/remove/<product_id>", methods=["POST"])
@login_required
def remove(product_id):

    remove_from_cart(
        current_user.id,
        product_id
    )

    return redirect(
        url_for("cart.view_cart")
    )


@cart.route("/clear", methods=["POST"])
@login_required
def clear():

    from models.cart import clear_cart

    clear_cart(current_user.id)

    return redirect(
        url_for("cart.view_cart")
    )