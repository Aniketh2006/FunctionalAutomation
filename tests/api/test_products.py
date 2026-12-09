import pytest
from decimal import Decimal

pytestmark=[
    pytest.mark.api,
    pytest.mark.quick,
    pytest.mark.full
]


@pytest.fixture
def catalogue(api):

    response=api.request(
        "QUERY",
        "/products",
        json={
            "page":"0",
            "between":"price,1,100",
            "is_rental":"false"
        }
    )

    assert response.status_code==200

    data=response.json()["data"]

    assert isinstance(data,list)
    assert data

    return data


def test_products_api_returns_valid_products(catalogue):

    for product in catalogue:

        assert product["id"]
        assert product["name"]
        assert Decimal(str(product["price"]))>0


def test_product_ids_are_unique(catalogue):

    ids=[product["id"] for product in catalogue]

    assert len(ids)==len(set(ids))


def test_product_details_match_catalogue(api,catalogue):

    product=catalogue[0]

    response=api.get(
        f"/products/{product['id']}"
    )

    assert response.status_code==200

    details=response.json()

    assert details["id"]==product["id"]

    assert details["name"]==product["name"]

    assert Decimal(str(details["price"]))==Decimal(
        str(product["price"])
    )


def test_product_search_returns_matching_products(api):

    response=api.request(
        "QUERY",
        "/products/search",
        json={"q":"Hammer"}
    )

    assert response.status_code==200

    products=response.json()["data"]

    assert products

    assert all(
        "hammer" in product["name"].lower()
        for product in products
    )


def test_unknown_product_search_returns_empty_list(api):

    response=api.request(
        "QUERY",
        "/products/search",
        json={"q":"nonexistenttoolxyz987654"}
    )

    assert response.status_code==200

    assert response.json()["data"]==[]
