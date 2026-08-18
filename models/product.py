from bson.objectid import ObjectId

from models import products_collection


def get_all_products():

    return list(
        products_collection.find().sort("_id", -1)
    )


def get_product(product_id):

    try:

        return products_collection.find_one({
            "_id": ObjectId(product_id)
        })

    except Exception:

        return None


def create_product(
    name,
    description,
    price,
    stock,
    image=""
):

    product = {

        "name": name,

        "description": description,

        "price": float(price),

        "stock": int(stock),

        "image": image
    }

    return products_collection.insert_one(product)


def update_product(
    product_id,
    name,
    description,
    price,
    stock,
    image=""
):

    return products_collection.update_one(

        {
            "_id": ObjectId(product_id)
        },

        {
            "$set": {

                "name": name,

                "description": description,

                "price": float(price),

                "stock": int(stock),

                "image": image
            }
        }
    )


def delete_product(product_id):

    return products_collection.delete_one({

        "_id": ObjectId(product_id)

    })