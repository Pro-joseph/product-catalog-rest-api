from flask import abort, jsonify, request

from service import app, db
from service.models import DataValidationError, Product


def not_found(product_id):
    abort(404, description=f"Product with id '{product_id}' was not found.")


@app.route("/")
def index():
    return jsonify({"name": "Product Catalog REST API"}), 200


@app.route("/products", methods=["POST"])
def create_products():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        abort(400, description="Invalid JSON body")
    product = Product()
    try:
        product.deserialize(data)
    except DataValidationError as error:
        abort(400, description=str(error))
    product.create()
    return jsonify(product.serialize()), 201


@app.route("/products/<int:product_id>", methods=["GET"])
def get_products(product_id):
    product = Product.find(product_id)
    if product is None:
        not_found(product_id)
    return jsonify(product.serialize()), 200


@app.route("/products/<int:product_id>", methods=["PUT"])
def update_products(product_id):
    product = Product.find(product_id)
    if product is None:
        not_found(product_id)
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        abort(400, description="Invalid JSON body")
    try:
        product.deserialize(data)
    except DataValidationError as error:
        abort(400, description=str(error))
    product.update()
    return jsonify(product.serialize()), 200


@app.route("/products/<int:product_id>", methods=["DELETE"])
def delete_products(product_id):
    product = Product.find(product_id)
    if product is not None:
        product.delete()
    return "", 204


@app.route("/products", methods=["GET"])
def list_products():
    name = request.args.get("name")
    category = request.args.get("category")
    available = request.args.get("available")

    if name:
        products = Product.find_by_name(name)
    elif category:
        products = Product.find_by_category(category)
    elif available is not None:
        products = Product.find_by_availability(available)
    else:
        products = Product.all()

    return jsonify([product.serialize() for product in products]), 200


# Direct aliases keep the route helpers usable in applications and tests that
# import function names without the plural naming convention.
create_product = create_products
get_product = get_products
update_product = update_products
delete_product = delete_products
list_all_products = list_products


@app.route("/products/name/<string:name>", methods=["GET"])
def list_products_by_name(name):
    products = Product.find_by_name(name)
    return jsonify([product.serialize() for product in products]), 200


@app.route("/products/category/<string:category>", methods=["GET"])
def list_products_by_category(category):
    products = Product.find_by_category(category)
    return jsonify([product.serialize() for product in products]), 200


@app.route("/products/available/<string:available>", methods=["GET"])
def list_products_by_availability(available):
    products = Product.find_by_availability(available)
    return jsonify([product.serialize() for product in products]), 200

