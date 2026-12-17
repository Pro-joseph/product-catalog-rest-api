from flask import Flask
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///catalog.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["TESTING"] = False

db = SQLAlchemy(app)

from service import routes  # noqa: E402,F401
from service.models import Product  # noqa: E402,F401


def init_db():
    with app.app_context():
        db.create_all()
