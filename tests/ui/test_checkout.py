import pytest
from playwright.sync_api import expect

pytestmark=[
    pytest.mark.ui,
    pytest.mark.full
]


def test_checkout_login_preserves_cart(
    authenticated_checkout
):

    cart,name,price,quantity=authenticated_checkout

    page=cart.page

    expect(
        page.locator("[data-test='nav-menu']")
    ).to_be_visible()

    expect(cart.cart_badge).to_have_text(
        str(quantity)
    )

    expect(
        page.locator("[data-test='proceed-2']")
    ).to_be_visible()


def test_empty_billing_address_prevents_checkout(
    authenticated_checkout
):

    from pages.checkout_page import CheckoutPage

    cart,name,price,quantity=authenticated_checkout

    checkout=CheckoutPage(cart.page)

    checkout.open_billing()

    expect(
        checkout.proceed_to_payment
    ).to_be_disabled()


def test_valid_billing_opens_payment_stage(
    authenticated_checkout
):

    from pages.checkout_page import CheckoutPage

    cart,name,price,quantity=authenticated_checkout

    checkout=CheckoutPage(cart.page)

    checkout.open_billing()

    checkout.fill_billing_address()

    checkout.open_payment()

    expected_methods={
        "bank-transfer",
        "cash-on-delivery",
        "credit-card",
        "buy-now-pay-later",
        "gift-card"
    }

    actual_methods=set(
        checkout.get_payment_methods()
    )

    assert expected_methods.issubset(actual_methods)

    expect(
        checkout.finish_button
    ).to_be_visible()

    expect(cart.cart_badge).to_have_text(
        str(quantity)
    )


def test_payment_method_selection_works(
    payment_checkout
):

    checkout,cart,name,price,quantity=payment_checkout

    methods=[
        "bank-transfer",
        "credit-card",
        "buy-now-pay-later",
        "gift-card",
        "cash-on-delivery"
    ]

    for method in methods:

        checkout.payment_method.select_option(
            value=method
        )

        expect(
            checkout.payment_method
        ).to_have_value(method)

    expect(cart.cart_badge).to_have_text(
        str(quantity)
    )


def test_missing_payment_method_prevents_submission(
    payment_checkout
):

    checkout,cart,name,price,quantity=payment_checkout

    expect(checkout.payment_method).to_have_value("")

    expect(checkout.finish_button).to_be_disabled()


def test_empty_credit_card_details_rejected(
    payment_checkout
):

    checkout,cart,name,price,quantity=payment_checkout

    checkout.payment_method.select_option(
        value="credit-card"
    )

    fields=[
        "credit_card_number",
        "expiration_date",
        "cvv",
        "card_holder_name"
    ]

    for field in fields:

        locator=checkout.page.locator(
            f"[data-test='{field}']"
        )

        expect(locator).to_be_visible()

        expect(locator).to_have_value("")

    if checkout.finish_button.is_enabled():

        checkout.finish_button.click()

        expect(
            checkout.page.get_by_text(
                "Payment was successful",
                exact=False
            )
        ).not_to_be_visible()

        expect(checkout.finish_button).to_have_text(
            "Check payment"
        )

        print("Visible validation messages:")

        for element in checkout.page.locator(
            "[role='alert'], .alert, .invalid-feedback"
        ).all():

            if element.is_visible():
                print(element.inner_text())

    else:

        expect(checkout.finish_button).to_be_disabled()

    expect(cart.cart_badge).to_have_text(
        str(quantity)
    )
