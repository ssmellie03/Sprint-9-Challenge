import pytest
import random 

from acme import Product
from acme_report import generate_products, ADJECTIVES, NOUNS

def test_default_product_price():
    prod = Product('Test Product')
    assert prod.price == 10

def test_default_product_attributes():
    prod = Product('Another Product')
    assert prod.weight == 20
    assert pytest.approx(prod.flammability, rel=1e-6) == 0.5
    assert 1000000 <= prod.identifier <= 9999999

def test_stealability_and_explode():
    p1 = Product('Cheap Heavy', price=2, weight=10, flammability=0.1)
    assert p1.stealability() == "Not so stealable..."
    assert p1.explode() == "...fizzle."

    p2 = Product('Moderate', price=10, weight=20, flammability=0.6)
    assert p2.stealability() == "Kinda stealable."
    assert p2.explode() == "...boom!"

    p3 = Product('Expensive Light', price=200, weight=10, flammability=6.0)
    assert p3.stealability() == "Very stealable!"
    assert p3.explode() == "...BABOOM!!"

def test_generate_products_default_count_and_types():
    prods = generate_products()
    assert isinstance(prods, list)
    assert len(prods) == 30
    for p in prods:
        assert isinstance(p, Product)
        parts = p.name.split()
        assert len(parts) >= 2
        assert parts[0] in ADJECTIVES
        noun_part = " ".join(parts[1:])
        assert noun_part in NOUNS