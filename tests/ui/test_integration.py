import pytest

from decimal import Decimal
from urllib.parse import urlsplit
from playwright.sync_api import expect

pytestmark=[
    pytest.mark.ui,
    pytest.mark.full,
    pytest.mark.e2e
]


def test_product_ui_matches_backend_api(
    product_details_page,api
):

    details=product_details_page

    page=details.page

    product_id=urlsplit(
        page.url
    ).path.rstrip("/").split("/")[-1]

    response=api.get(
        f"/products/{product_id}"
    )

    assert response.status_code==200

    product=response.json()

    assert product["id"]==product_id

    ui_name=details.get_name()

    api_name=product["name"]

    assert ui_name==api_name

    ui_price=details.get_price()

    api_price=Decimal(str(product["price"]))

    assert ui_price==api_price

    expect(
        page.locator("[data-test='product-description']")
    ).to_have_text(
        product["description"],
        timeout=30000
    )


def test_cart_ui_matches_backend_api(
    product_details_page,api
):

    details=product_details_page

    page=details.page

    product_id=urlsplit(
        page.url
    ).path.rstrip("/").split("/")[-1]

    name=details.get_name()

    price=details.get_price()

    details.increase_quantity()

    expect(details.quantity).to_have_value("2")

    with page.expect_response(
        lambda r: (
            urlsplit(r.url).hostname==
            "api.practicesoftwaretesting.com"
            and urlsplit(r.url).path=="/carts"
            and r.request.method=="POST"
        ),
        timeout=30000
    ) as cart_info:

        details.add_to_cart()

    response=cart_info.value

    assert response.status==201

    cart_id=response.json()["id"]

    try:

        from pages.cart_page import CartPage

        cart=CartPage(page)

        expect(cart.cart_badge).to_have_text(
            "2",timeout=30000
        )

        cart.open()

        response=api.get(f"/carts/{cart_id}")

        assert response.status_code==200

        data=response.json()

        assert data["id"]==cart_id

        items=data["cart_items"]

        assert len(items)==1

        item=items[0]

        assert item["product_id"]==product_id

        assert item["product"]["name"]==name

        assert item["quantity"]==2

        api_price=Decimal(
            str(item["product"]["price"])
        )

        assert api_price==price

        assert cart.get_product_name()==name

        assert cart.get_quantity()==item["quantity"]

        assert cart.get_unit_price()==api_price

        expected_total=price*2

        assert cart.get_cart_total()==expected_total

        assert cart.get_cart_total()==(
            api_price*item["quantity"]
        )

    finally:

        response=api.delete(f"/carts/{cart_id}")

        assert response.status_code==204
