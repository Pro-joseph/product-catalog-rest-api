from decimal import Decimal

from sqlalchemy import inspect

from service import db


class DataValidationError(Exception):
    pass


class Product(db.Model):
    __tablename__ = "products"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(63), nullable=False)
    description = db.Column(db.String(250), nullable=True)
    category = db.Column(db.String(63), nullable=True)
    price = db.Column(db.Numeric(10, 2), nullable=False)
    available = db.Column(db.Boolean, nullable=False, default=False)

    def __repr__(self):
        return f"<Product {self.name} id={self.id}>"

    def serialize(self):
        price = self.price
        if isinstance(price, Decimal):
            price = float(price)
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "category": self.category,
            "price": price,
            "available": bool(self.available),
        }

    def deserialize(self, data):
        try:
            self.name = data["name"]
            self.description = data.get("description", "")
            self.category = data.get("category", "")
            self.price = Decimal(str(data["price"]))
            available = data.get("available", False)
            if isinstance(available, str):
                available = available.lower() in ("true", "1", "yes", "t")
            self.available = bool(available)
        except (KeyError, TypeError, ValueError) as error:
            raise DataValidationError(str(error)) from error
        return self

    def create(self):
        db.session.add(self)
        db.session.commit()

    def update(self):
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()

    @classmethod
    def all(cls):
        return cls.query.all()

    @classmethod
    def find(cls, product_id):
        return db.session.get(cls, product_id)

    @classmethod
    def find_by_name(cls, name):
        return cls.query.filter(cls.name.ilike(f"%{name}%")).all()

    @classmethod
    def find_by_category(cls, category):
        return cls.query.filter(cls.category.ilike(f"%{category}%")).all()

    @classmethod
    def find_by_availability(cls, available):
        if isinstance(available, str):
            available = available.lower() in ("true", "1", "yes", "t")
        return cls.query.filter_by(available=bool(available)).all()
