from decimal import Decimal

import factory

from service import db
from service.models import Product


def get_sqlalchemy_session():
    return db.session


class ProductFactory(factory.alchemy.SQLAlchemyModelFactory):
    class Meta:
        model = Product
        sqlalchemy_session_factory = get_sqlalchemy_session
        sqlalchemy_session_persistence = "commit"

    name = factory.Faker("word")
    description = factory.Faker("sentence")
    category = factory.Iterator(["TOYS", "CLOTHING", "FOOD", "TOOLS"])
    price = factory.LazyFunction(
        lambda: Decimal(str(round(__import__("random").uniform(1, 100), 2)))
    )
    available = factory.Faker("boolean")
