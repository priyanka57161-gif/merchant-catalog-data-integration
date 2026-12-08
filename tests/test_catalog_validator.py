
import pandas as pd
from src.catalog_validator import validate_catalog


def test_valid_catalog():
    df = pd.DataFrame({
        "product_id": [1, 2],
        "product_name": ["Apple", "Milk"],
        "price": [50, 30],
        "category": ["Fruits", "Dairy"]
    })

    assert validate_catalog(df) == []


def test_duplicate_product_ids():
    df = pd.DataFrame({
        "product_id": [1, 1],
        "product_name": ["Apple", "Milk"],
        "price": [50, 30],
        "category": ["Fruits", "Dairy"]
    })

    assert "Duplicate product IDs found" in validate_catalog(df)


def test_missing_product_name():
    df = pd.DataFrame({
        "product_id": [1],
        "product_name": [None],
        "price": [50],
        "category": ["Fruits"]
    })

    assert "Missing product names found" in validate_catalog(df)
  
