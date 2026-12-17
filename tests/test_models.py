from decimal import Decimal

import pytest

from service import app, db
from service.models import Product
from tests.factories import ProductFactory


@pytest.fixture(autouse=True)
def clean_database():
    app.config["TESTING"] = True
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
    with app.app_context():
        db.drop_all()
        db.create_all()
        yield
        db.session.remove()
        db.drop_all()


def create_product(**overrides):
    data = {
        "name": "Widget",
        "description": "A useful widget",
        "category": "TOOLS",
        "price": Decimal("12.50"),
        "available": True,
    }
    data.update(overrides)
    return ProductFactory(**data)


def test_read_a_product():
    product = create_product()
    found = Product.find(product.id)
    assert found.name == "Widget"


def test_update_a_product():
    product = create_product(name="Old")
    product.name = "New"
    product.update()
    assert Product.find(product.id).name == "New"


def test_delete_a_product():
    product = create_product()
    product_id = product.id
    product.delete()
    assert Product.find(product_id) is None


def test_list_all_products():
    create_product(name="One")
    create_product(name="Two")
    assert len(Product.all()) == 2


def test_find_by_name():
    create_product(name="Red Hat")
    create_product(name="Blue Shirt")
    assert len(Product.find_by_name("red")) == 1


def test_find_by_category():
    create_product(category="FOOD")
    create_product(category="TOOLS")
    assert len(Product.find_by_category("food")) == 1


def test_find_by_availability():
    create_product(available=True)
    create_product(available=False)
    assert len(Product.find_by_availability(True)) == 1
