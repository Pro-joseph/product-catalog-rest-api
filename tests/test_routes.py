import pytest

from service import app, db


@pytest.fixture(autouse=True)
def client():
    app.config["TESTING"] = True
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
    with app.app_context():
        db.drop_all()
        db.create_all()
    with app.test_client() as test_client:
        yield test_client
    with app.app_context():
        db.session.remove()
        db.drop_all()


def make_product(client, name="Widget", category="TOOLS", available=True):
    response = client.post(
        "/products",
        json={
            "name": name,
            "description": "Test product",
            "category": category,
            "price": 12.50,
            "available": available,
        },
    )
    assert response.status_code == 201
    return response.get_json()


def test_read_a_product(client):
    product = make_product(client)
    response = client.get(f"/products/{product['id']}")
    assert response.status_code == 200
    assert response.get_json()["name"] == "Widget"


def test_update_a_product(client):
    product = make_product(client)
    product["name"] = "Updated"
    response = client.put(f"/products/{product['id']}", json=product)
    assert response.status_code == 200
    assert response.get_json()["name"] == "Updated"


def test_delete_a_product(client):
    product = make_product(client)
    response = client.delete(f"/products/{product['id']}")
    assert response.status_code == 204
    assert client.get(f"/products/{product['id']}").status_code == 404


def test_list_all_products(client):
    make_product(client, "One")
    make_product(client, "Two")
    response = client.get("/products")
    assert response.status_code == 200
    assert len(response.get_json()) == 2


def test_list_by_name(client):
    make_product(client, "Red Hat")
    make_product(client, "Blue Shirt")
    response = client.get("/products?name=Red")
    assert len(response.get_json()) == 1


def test_list_by_category(client):
    make_product(client, category="FOOD")
    make_product(client, category="TOOLS")
    response = client.get("/products?category=food")
    assert len(response.get_json()) == 1


def test_list_by_availability(client):
    make_product(client, available=True)
    make_product(client, available=False)
    response = client.get("/products?available=true")
    assert len(response.get_json()) == 1
