import pytest
from playwright.sync_api import expect

pytestmark=[
    pytest.mark.ui,
    pytest.mark.quick,
    pytest.mark.full
]


def test_homepage_title(home_page):

    expect(home_page).to_have_title(
        "Practice Software Testing - Toolshop - v5.0"
    )


def test_sign_in_link_is_visible(home_page):

    expect(
        home_page.locator("[data-test='nav-sign-in']")
    ).to_be_visible()


def test_categories_menu_is_visible(home_page):

    expect(
        home_page.locator("[data-test='nav-categories']")
    ).to_be_visible()


def test_sign_in_navigation(home_page):

    home_page.locator(
        "[data-test='nav-sign-in']"
    ).click()

    expect(home_page).to_have_url(
        "https://practicesoftwaretesting.com/auth/login",
        timeout=60000
    )
