import pytest
from playwright.sync_api import expect

pytestmark=[
    pytest.mark.ui,
    pytest.mark.full
]


def test_product_default_quantity_is_one(
    product_details_page
):

    expect(
        product_details_page.quantity
    ).to_have_value("1")


def test_increase_quantity_updates_value(
    product_details_page
):

    initial=product_details_page.get_quantity()

    product_details_page.increase_quantity()

    expect(
        product_details_page.quantity
    ).to_have_value(str(initial+1))


def test_decrease_quantity_updates_value(
    product_details_page
):

    product_details_page.increase_quantity()

    expect(
        product_details_page.quantity
    ).to_have_value("2")

    product_details_page.decrease_quantity()

    expect(
        product_details_page.quantity
    ).to_have_value("1")


def test_quantity_cannot_decrease_below_one(
    product_details_page
):

    expect(
        product_details_page.quantity
    ).to_have_value("1")

    button=product_details_page.decrease_button

    if button.is_enabled():

        product_details_page.decrease_quantity()

    expect(
        product_details_page.quantity
    ).to_have_value("1")


def test_cart_displays_selected_product_and_correct_total(
    populated_cart
):

    cart,name,price,quantity=populated_cart

    assert cart.get_product_name()==name

    expect(cart.quantity.first).to_have_value(
        str(quantity)
    )

    assert cart.get_quantity()==quantity

    assert cart.get_unit_price()==price

    expected_total=price*quantity

    assert cart.get_line_price()==expected_total

    assert cart.get_cart_total()==expected_total

    expect(cart.cart_badge).to_have_text(
        str(quantity)
    )


def test_cart_continue_shopping_returns_to_catalogue(
    populated_cart,base_url
):

    cart,name,price,quantity=populated_cart

    cart.continue_shopping()

    expect(cart.page).to_have_url(
        base_url.rstrip("/")+"/",
        timeout=30000
    )

    expect(
        cart.page.locator(
            "[data-test='product-name']"
        ).first
    ).to_be_visible(timeout=60000)

    expect(cart.cart_badge).to_have_text(
        str(quantity)
    )


def test_cart_quantity_update_recalculates_total(
    populated_cart
):

    cart,name,price,quantity=populated_cart

    new_quantity=quantity+1

    cart.quantity.first.fill(str(new_quantity))

    cart.quantity.first.press("Tab")

    expected_total=price*new_quantity

    expect(cart.quantity.first).to_have_value(
        str(new_quantity)
    )

    expect(cart.line_price.first).to_have_text(
        f"${expected_total:.2f}",
        timeout=30000
    )

    expect(cart.cart_total).to_have_text(
        f"${expected_total:.2f}",
        timeout=30000
    )

    assert cart.get_cart_total()==expected_total


def test_remove_product_empties_cart(populated_cart):

    cart,name,price,quantity=populated_cart

    remove_button=cart.page.locator(
        "tr a.btn-danger"
    )

    expect(remove_button).to_have_count(1)

    remove_button.click()

    expect(cart.product_title).to_have_count(
        0,timeout=30000
    )

    expect(cart.quantity).to_have_count(0)

    expect(cart.cart_badge).not_to_be_visible(
        timeout=30000
    )
