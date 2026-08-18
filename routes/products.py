from flask import (
    Blueprint,
    request,
    redirect,
    url_for,
    render_template,
    jsonify
)

from flask_login import (
    login_required,
    current_user
)

from models.product import (
    get_all_products,
    get_product,
    create_product,
    update_product,
    delete_product
)


products = Blueprint(
    "products",
    __name__,
    url_prefix="/products"
)


def admin_required():

    return (
        current_user.is_authenticated
        and current_user.role == "admin"
    )


@products.route("/")
def list_products():

    product_list = get_all_products()

    return render_template(
        "products.html",
        products=product_list
    )


@products.route("/add", methods=["GET", "POST"])
@login_required
def add_product():

    if not admin_required():

        return "Unauthorized", 403

    if request.method == "POST":

        create_product(

            request.form["name"],

            request.form["description"],

            request.form["price"],

            request.form["stock"],

            request.form.get("image", "")
        )

        return redirect(
            url_for("products.list_products")
        )

    return render_template(
        "add_product.html"
    )


@products.route(
    "/edit/<product_id>",
    methods=["GET", "POST"]
)
@login_required
def edit_product(product_id):

    if not admin_required():

        return "Unauthorized", 403

    product = get_product(product_id)

    if not product:

        return "Product not found", 404

    if request.method == "POST":

        update_product(

            product_id,

            request.form["name"],

            request.form["description"],

            request.form["price"],

            request.form["stock"],

            request.form.get("image", "")
        )

        return redirect(
            url_for("products.list_products")
        )

    return render_template(
        "edit_product.html",
        product=product
    )


@products.route(
    "/delete/<product_id>"
)
@login_required
def delete(product_id):

    if not admin_required():

        return "Unauthorized", 403

    delete_product(product_id)

    return redirect(
        url_for("products.list_products")
    )


@products.route("/api")
def product_api():

    product_list = get_all_products()

    for product in product_list:

        product["_id"] = str(
            product["_id"]
        )

    return jsonify(product_list)