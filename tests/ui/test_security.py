import pytest
from playwright.sync_api import expect

pytestmark=[
    pytest.mark.ui,
    pytest.mark.full
]


def test_logout_removes_authenticated_access(
    login_page,credentials
):

    email,password=credentials

    login_page.login(email,password)

    page=login_page.page

    expect(page).to_have_url(
        login_page.base_url+"/account",
        timeout=60000
    )

    menu=page.locator(
        "[data-test='nav-menu']"
    )

    expect(menu).to_be_visible()

    menu.click()

    page.locator(
        "[data-test='nav-sign-out']"
    ).click()

    expect(
        page.locator("[data-test='nav-sign-in']")
    ).to_be_visible(timeout=30000)

    expect(menu).not_to_be_visible()

    # Attempt to reopen the protected account page

    page.goto(
        login_page.base_url+"/account",
        wait_until="commit",
        timeout=90000
    )

    expect(page).to_have_url(
        login_page.base_url+"/auth/login",
        timeout=60000
    )

    expect(
        page.locator("[data-test='email']")
    ).to_be_visible()
