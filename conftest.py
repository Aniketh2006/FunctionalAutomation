import os
import pytest

from pathlib import Path
from dotenv import load_dotenv
from api.api_client import APIClient

ENV_FILE=Path(__file__).resolve().parent/".env"

load_dotenv(ENV_FILE)


@pytest.fixture(scope="session")
def base_url():

    url=os.getenv("BASE_URL")

    assert url, "BASE_URL missing"

    return url


@pytest.fixture(scope="session")
def api_url():

    url=os.getenv("API_URL")

    assert url, "API_URL missing"

    return url


@pytest.fixture
def api(api_url):

    client=APIClient(api_url)

    try:

        yield client

    finally:

        client.close()


@pytest.fixture
def home_page(page,base_url):

    page.set_default_timeout(30000)

    page.set_default_navigation_timeout(90000)

    response=page.goto(
        base_url,
        wait_until="commit"
    )

    assert response is not None
    assert response.ok, (
        f"Frontend HTTP {response.status}; "
        f"URL: {response.url}; "
        f"Server: {response.headers.get('server')}; "
        f"Cloudflare mitigation: {response.headers.get('cf-mitigated')}"
    )

    page.locator(
        "[data-test='nav-sign-in']"
    ).wait_for(
        state="visible",
        timeout=60000
    )

    return page


@pytest.fixture
def login_page(page,base_url):

    from pages.login_page import LoginPage

    page.set_default_timeout(30000)

    login=LoginPage(page,base_url)

    login.open()

    return login


@pytest.fixture(scope="session")
def credentials():

    mode=os.getenv("TEST_ACCOUNT_MODE","manual").lower()

    if mode=="auto":

        from api.test_account import create_test_account

        api_url=os.getenv("API_URL")

        assert api_url,"API_URL missing"

        return create_test_account(api_url)

    assert mode=="manual","Invalid TEST_ACCOUNT_MODE"

    email=os.getenv("TEST_EMAIL")
    password=os.getenv("TEST_PASSWORD")

    assert email and password,"Demo credentials not configured"

    assert email!="YOUR_DEMO_EMAIL"
    assert password!="YOUR_DEMO_PASSWORD"

    return email,password


@pytest.fixture
def products_page(home_page):

    from pages.products_page import ProductsPage

    products=ProductsPage(home_page)

    products.wait_for_products()

    return products


@pytest.fixture
def product_details_page(products_page):

    from pages.product_details_page import ProductDetailsPage

    products_page.open_first_product()

    products_page.page.wait_for_url(
        "**/product/**",
        timeout=60000
    )

    details=ProductDetailsPage(
        products_page.page
    )

    details.wait_until_loaded()

    return details


@pytest.fixture
def populated_cart(product_details_page):

    from pages.cart_page import CartPage
    from playwright.sync_api import expect

    details=product_details_page

    name=details.get_name()
    price=details.get_price()

    details.increase_quantity()

    expect(details.quantity).to_have_value("2")

    expect(details.add_to_cart_button).to_be_enabled()

    details.add_to_cart()

    cart=CartPage(details.page)

    expect(cart.cart_badge).to_have_text(
        "2",timeout=30000
    )

    cart.open()

    return cart,name,price,2


@pytest.fixture
def authenticated_checkout(
    populated_cart,credentials,base_url
):

    from pages.login_page import LoginPage
    from playwright.sync_api import expect
    from urllib.parse import urlsplit

    cart,name,price,quantity=populated_cart

    page=cart.page

    email,password=credentials

    cart.proceed_to_checkout()

    login=LoginPage(page,base_url)

    expect(login.email).to_be_visible(
        timeout=30000
    )

    with page.expect_response(
        lambda r: (
            urlsplit(r.url).hostname==
            "api.practicesoftwaretesting.com"
            and urlsplit(r.url).path=="/users/login"
            and r.request.method=="POST"
        ),
        timeout=60000
    ) as response_info:

        login.login(email,password)

    assert response_info.value.status==200

    expect(cart.cart_badge).to_have_text(
        str(quantity),
        timeout=30000
    )

    expect(
        page.locator("[data-test='proceed-2']")
    ).to_be_visible(timeout=30000)

    return cart,name,price,quantity


@pytest.fixture
def payment_checkout(authenticated_checkout):

    from pages.checkout_page import CheckoutPage

    cart,name,price,quantity=authenticated_checkout

    checkout=CheckoutPage(cart.page)

    checkout.open_billing()

    checkout.fill_billing_address()

    checkout.open_payment()

    return checkout,cart,name,price,quantity


@pytest.fixture
def authenticated_api(api,credentials):

    email,password=credentials

    response=api.post(
        "/users/login",
        json={
            "email":email,
            "password":password
        }
    )

    assert response.status_code==200

    data=response.json()

    token=data.get("access_token")

    assert isinstance(token,str) and token.strip()

    api.set_token(token)

    return api


@pytest.fixture
def available_product(api):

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

    products=response.json()["data"]

    product=next(
        (
            p for p in products
            if p.get("in_stock") is True
        ),
        None
    )

    assert product is not None,"No in-stock product found"

    return product


@pytest.fixture
def empty_api_cart(api):

    response=api.post("/carts",json={})

    assert response.status_code==201

    cart_id=response.json()["id"]

    assert isinstance(cart_id,str) and cart_id

    try:

        yield cart_id

    finally:

        response=api.delete(f"/carts/{cart_id}")

        assert response.status_code==204


@pytest.fixture
def populated_api_cart(
    api,empty_api_cart,available_product
):

    cart_id=empty_api_cart

    product=available_product

    response=api.post(
        f"/carts/{cart_id}",
        json={
            "product_id":product["id"],
            "quantity":2
        }
    )

    assert response.status_code==200

    return cart_id,product
