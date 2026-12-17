from decimal import Decimal

from service.models import Product
from tests.base import DatabaseTestCase
from tests.factories import ProductFactory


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


class ProductModelTests(DatabaseTestCase):
    def test_read_a_product(self):
        product = create_product()
        found = Product.find(product.id)
        self.assertEqual(found.name, "Widget")

    def test_update_a_product(self):
        product = create_product(name="Old")
        product.name = "New"
        product.update()
        self.assertEqual(Product.find(product.id).name, "New")

    def test_delete_a_product(self):
        product = create_product()
        product_id = product.id
        product.delete()
        self.assertIsNone(Product.find(product_id))

    def test_list_all_products(self):
        create_product(name="One")
        create_product(name="Two")
        self.assertEqual(len(Product.all()), 2)

    def test_find_by_name(self):
        create_product(name="Red Hat")
        create_product(name="Blue Shirt")
        self.assertEqual(len(Product.find_by_name("red")), 1)

    def test_find_by_category(self):
        create_product(category="FOOD")
        create_product(category="TOOLS")
        self.assertEqual(len(Product.find_by_category("food")), 1)

    def test_find_by_availability(self):
        create_product(available=True)
        create_product(available=False)
        self.assertEqual(len(Product.find_by_availability(True)), 1)
