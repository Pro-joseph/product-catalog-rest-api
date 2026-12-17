from service import app
from tests.base import DatabaseTestCase


class ProductRouteTests(DatabaseTestCase):
    def setUp(self):
        super().setUp()
        self.client = app.test_client()

    def make_product(self, name="Widget", category="TOOLS", available=True):
        response = self.client.post(
            "/products",
            json={
                "name": name,
                "description": "Test product",
                "category": category,
                "price": 12.50,
                "available": available,
            },
        )
        self.assertEqual(response.status_code, 201)
        return response.get_json()

    def test_read_a_product(self):
        product = self.make_product()
        response = self.client.get(f"/products/{product['id']}")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["name"], "Widget")

    def test_update_a_product(self):
        product = self.make_product()
        product["name"] = "Updated"
        response = self.client.put(f"/products/{product['id']}", json=product)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["name"], "Updated")

    def test_delete_a_product(self):
        product = self.make_product()
        response = self.client.delete(f"/products/{product['id']}")
        self.assertEqual(response.status_code, 204)
        self.assertEqual(
            self.client.get(f"/products/{product['id']}").status_code, 404
        )

    def test_list_all_products(self):
        self.make_product("One")
        self.make_product("Two")
        response = self.client.get("/products")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.get_json()), 2)

    def test_list_by_name(self):
        self.make_product("Red Hat")
        self.make_product("Blue Shirt")
        response = self.client.get("/products?name=Red")
        self.assertEqual(len(response.get_json()), 1)

    def test_list_by_category(self):
        self.make_product(category="FOOD")
        self.make_product(category="TOOLS")
        response = self.client.get("/products?category=food")
        self.assertEqual(len(response.get_json()), 1)

    def test_list_by_availability(self):
        self.make_product(available=True)
        self.make_product(available=False)
        response = self.client.get("/products?available=true")
        self.assertEqual(len(response.get_json()), 1)
