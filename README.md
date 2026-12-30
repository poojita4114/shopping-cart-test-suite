# Shopping Cart Test Suite

A small Python shopping cart project built to practise automated testing with **pytest**. The project implements cart operations and checks their expected behaviour through unit tests.

## Features

- Add products with a name, price, and quantity.
- Calculate the subtotal using each product's price and quantity.
- Apply the `SAVE10` coupon for a 10% discount.
- Prevent invalid coupon codes and repeated coupon applications.
- Calculate shipping based on the discounted subtotal.
- Calculate the final total, rounded to two decimal places.
- Validate that product quantity is at least 1.

## Business rules

| Rule | Behaviour |
|---|---|
| Add a product | Quantity defaults to 1 |
| Invalid quantity | A quantity below 1 raises `ValueError` |
| Subtotal | Sum of price × quantity for every item |
| `SAVE10` coupon | Applies a 10% discount |
| Coupon applied more than once | Raises `ValueError` |
| Invalid coupon code | Raises `ValueError` |
| Shipping | Free when the discounted subtotal is at least 500; otherwise 40 |
| Final total | Discounted subtotal + shipping, rounded to 2 decimal places |

## Project structure

```text
shopping-cart-test-suite/
├── src/
│   └── shopping_cart/
│       ├── __init__.py
│       └── cart.py
├── tests/
│   ├── conftest.py
│   └── test_cart.py
├── .gitignore
├── pyproject.toml
└── README.md
```

## Setup

The project requires Python 3.10 or later.

### 1. Clone the repository

```bash
git clone https://github.com/poojita4114/shopping-cart-test-suite.git
cd shopping-cart-test-suite
```

### 2. Create and activate a virtual environment

**Windows PowerShell:**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install the project and pytest

```bash
python -m pip install --upgrade pip
pip install -e .
pip install pytest
```

## Usage

```python
from shopping_cart.cart import ShoppingCart

cart = ShoppingCart()

cart.add("Laptop", 1000, qty=1)
cart.add("Mouse", 50, qty=2)

print(cart.subtotal())             # 1100

cart.apply_coupon("SAVE10")

print(cart.discounted_subtotal())  # 990.0
print(cart.shipping())             # 0
print(cart.total())                # 990.0
```

The coupon is optional. Without a coupon, `discounted_subtotal()` returns the regular subtotal.

## Run the tests

Run the full test suite from the project root:

```bash
pytest -v
```

The test suite covers product addition, quantity multiplication, invalid quantities, coupon validation, repeated coupon use, discount calculation, shipping, and final total calculation.

## Technologies

- Python
- pytest
- Git and GitHub

## Purpose

This project was built as a hands-on exercise in Python application structure, writing unit tests, validating inputs, handling exceptions, and using Git for version control.
