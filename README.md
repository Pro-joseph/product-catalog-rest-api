# Product Catalog REST API

A Flask REST API for creating, reading, updating, deleting, and searching
products in a catalog.

## Requirements

- Python 3.10 or later

## Run locally

```shell
python -m venv .venv
```

Activate the virtual environment, then install dependencies and start the API:

```shell
python -m pip install -r requirements.txt
python run.py
```

The service listens on `http://localhost:8080`. Use `GET /` to check the
service, or `GET /products` to list products.

## Lint and tests

```shell
python -m flake8 --count --select=E9,F63,F7,F82 --show-source --statistics service tests
python -m pytest -q
```

The GitHub Actions workflow runs both checks on pushes and pull requests.
