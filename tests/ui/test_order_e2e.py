import os
import re
import pytest

from playwright.sync_api import expect
from urllib.parse import urlsplit


pytestmark=[
    pytest.mark.ui,
    pytest.mark.full,
    pytest.mark.e2e
]


@pytest.mark.skipif(
    os.getenv("ALLOW_TEST_ORDER")!="1",
    reason="Simulated order creation requires explicit opt-in"
)
def test_complete_purchase_and_invoice_history(
    credentials,payment_checkout
):

    email,_=credentials

    assert not email.lower().endswith(
        "@practicesoftwaretesting.com"
    ), "Use a dedicated test account"

    checkout,cart,name,price,quantity=payment_checkout

    page=checkout.page

    expected_total=price*quantity

    checkout.payment_method.select_option(
        value="cash-on-delivery"
    )

    with page.expect_response(
        lambda r: (
            urlsplit(r.url).hostname==
            "api.practicesoftwaretesting.com"
            and urlsplit(r.url).path=="/payment/check"
            and r.request.method=="POST"
        ),
        timeout=30000
    ) as payment_info:

        checkout.finish_button.click()

    assert payment_info.value.status==200

    expect(
        page.get_by_text(
            "Payment was successful",
            exact=False
        )
    ).to_be_visible(timeout=30000)

    expect(checkout.finish_button).to_have_text(
        "Confirm"
    )

    with page.expect_response(
        lambda r: (
            urlsplit(r.url).hostname==
            "api.practicesoftwaretesting.com"
            and urlsplit(r.url).path=="/invoices"
            and r.request.method=="POST"
        ),
        timeout=60000
    ) as invoice_info:

        checkout.finish_button.click()

    response=invoice_info.value

    print("\n===== INVOICE API DIAGNOSTICS =====")
    print("Status:",response.status)

    if response.status!=201:

        try:
            data=response.json()

            for key in ["message","error","errors","detail"]:
                if key in data:
                    print(key,":",data[key])

        except ValueError:
            print("Response is not JSON")

    assert response.status==201, (
        f"Invoice creation failed: HTTP {response.status}"
    )

    confirmation=page.get_by_text(
        "Thanks for your order",
        exact=False
    )

    expect(confirmation).to_be_visible(
        timeout=60000
    )

    message=confirmation.inner_text()

    match=re.search(r"INV-\d+",message)

    assert match,"Invoice number missing"

    invoice_number=match.group()

    print("Invoice:",invoice_number)

    expect(cart.cart_badge).not_to_be_visible(
        timeout=30000
    )

    page.locator(
        "[data-test='nav-menu']"
    ).click()

    page.locator(
        "[data-test='nav-my-invoices']"
    ).click()

    invoice_row=page.get_by_role("row").filter(
        has_text=invoice_number
    )

    expect(invoice_row).to_be_visible(
        timeout=30000
    )

    expect(
        invoice_row.get_by_role("cell",name=f"${expected_total:.2f}",exact=True)
    ).to_be_visible(timeout=30000)

    print("Invoice total validation: PASS")

    print("Expected order total:",expected_total)
    print("Invoice row:",invoice_row.inner_text())

    print("Complete purchase workflow: PASS")
