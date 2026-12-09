import pytest
from decimal import Decimal

pytestmark=[
    pytest.mark.api,
    pytest.mark.full
]


def test_new_cart_is_empty(api,empty_api_cart):

    response=api.get(
        f"/carts/{empty_api_cart}"
    )

    assert response.status_code==200

    data=response.json()

    assert data["id"]==empty_api_cart

    assert data["cart_items"]==[]


def test_add_product_to_cart(api,populated_api_cart):

    cart_id,product=populated_api_cart

    response=api.get(f"/carts/{cart_id}")

    assert response.status_code==200

    items=response.json()["cart_items"]

    assert len(items)==1

    assert items[0]["product_id"]==product["id"]

    assert items[0]["quantity"]==2

    assert items[0]["product"]["name"]==product["name"]


def test_cart_product_price_matches_catalogue(
    api,populated_api_cart
):

    cart_id,product=populated_api_cart

    response=api.get(f"/carts/{cart_id}")

    assert response.status_code==200

    item=response.json()["cart_items"][0]

    expected_price=Decimal(str(product["price"]))

    actual_price=Decimal(
        str(item["product"]["price"])
    )

    assert actual_price==expected_price


def test_update_cart_quantity(api,populated_api_cart):

    cart_id,product=populated_api_cart

    response=api.put(
        f"/carts/{cart_id}/product/quantity",
        json={
            "product_id":product["id"],
            "quantity":3
        }
    )

    assert response.status_code==200

    response=api.get(f"/carts/{cart_id}")

    assert response.status_code==200

    items=response.json()["cart_items"]

    assert len(items)==1

    assert items[0]["product_id"]==product["id"]

    assert items[0]["quantity"]==3


def test_remove_product_from_cart(
    api,populated_api_cart
):

    cart_id,product=populated_api_cart

    response=api.delete(
        f"/carts/{cart_id}/product/{product['id']}"
    )

    assert response.status_code==204

    response=api.get(f"/carts/{cart_id}")

    assert response.status_code==200

    assert response.json()["cart_items"]==[]


@pytest.mark.e2e
def test_complete_cart_api_lifecycle(
    api,empty_api_cart,available_product
):

    cart_id=empty_api_cart

    product=available_product

    product_id=product["id"]

    price=Decimal(str(product["price"]))

    # Add product

    response=api.post(
        f"/carts/{cart_id}",
        json={
            "product_id":product_id,
            "quantity":2
        }
    )

    assert response.status_code==200

    # Retrieve cart

    response=api.get(f"/carts/{cart_id}")

    assert response.status_code==200

    items=response.json()["cart_items"]

    assert len(items)==1

    assert items[0]["product_id"]==product_id

    assert items[0]["quantity"]==2

    # Update quantity

    response=api.put(
        f"/carts/{cart_id}/product/quantity",
        json={
            "product_id":product_id,
            "quantity":3
        }
    )

    assert response.status_code==200

    # Verify updated cart

    response=api.get(f"/carts/{cart_id}")

    assert response.status_code==200

    items=response.json()["cart_items"]

    assert len(items)==1

    item=items[0]

    assert item["product_id"]==product_id

    assert item["quantity"]==3

    expected_total=price*3

    calculated_total=Decimal(
        str(item["product"]["price"])
    )*item["quantity"]

    assert calculated_total==expected_total

    # Remove product

    response=api.delete(
        f"/carts/{cart_id}/product/{product_id}"
    )

    assert response.status_code==204

    # Verify empty cart

    response=api.get(f"/carts/{cart_id}")

    assert response.status_code==200

    assert response.json()["cart_items"]==[]
