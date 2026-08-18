from models import db


def get_cart(user_id):
    return db.carts.find_one({"user_id": str(user_id)})


def create_cart(user_id):
    cart = {
        "user_id": str(user_id),
        "items": []
    }

    result = db.carts.insert_one(cart)
    cart["_id"] = result.inserted_id

    return cart


def add_to_cart(user_id, product, quantity=1):

    cart = get_cart(user_id)

    if not cart:
        cart = create_cart(user_id)

    product_id = str(product["_id"])

    existing_item = None

    for item in cart["items"]:
        if item["product_id"] == product_id:
            existing_item = item
            break

    if existing_item:

        existing_item["quantity"] += quantity

    else:

        cart["items"].append({
            "product_id": product_id,
            "name": product["name"],
            "price": float(product["price"]),
            "image": product.get("image", ""),
            "quantity": quantity
        })

    db.carts.update_one(
        {"user_id": str(user_id)},
        {
            "$set": {
                "items": cart["items"]
            }
        }
    )


def update_cart_item(user_id, product_id, quantity):

    cart = get_cart(user_id)

    if not cart:
        return

    if quantity <= 0:
        remove_from_cart(user_id, product_id)
        return

    for item in cart["items"]:

        if item["product_id"] == str(product_id):
            item["quantity"] = quantity

    db.carts.update_one(
        {"user_id": str(user_id)},
        {
            "$set": {
                "items": cart["items"]
            }
        }
    )


def remove_from_cart(user_id, product_id):

    cart = get_cart(user_id)

    if not cart:
        return

    items = [
        item
        for item in cart["items"]
        if item["product_id"] != str(product_id)
    ]

    db.carts.update_one(
        {"user_id": str(user_id)},
        {
            "$set": {
                "items": items
            }
        }
    )


def clear_cart(user_id):

    db.carts.update_one(
        {"user_id": str(user_id)},
        {
            "$set": {
                "items": []
            }
        }
    )


def get_cart_total(cart):

    if not cart:
        return 0

    total = 0

    for item in cart.get("items", []):

        total += (
            float(item["price"])
            * int(item["quantity"])
        )

    return total