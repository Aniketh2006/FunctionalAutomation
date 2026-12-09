from decimal import Decimal
from urllib.parse import urlsplit
from playwright.sync_api import expect


class ProductsPage:

    def __init__(self,page):

        self.page=page

        self.names=page.locator(
            "[data-test='product-name']"
        )

        self.prices=page.locator(
            "[data-test='product-price']"
        )

        self.search_input=page.locator(
            "[data-test='search-query']"
        )

        self.search_button=page.locator(
            "[data-test='search-submit']"
        )

        self.reset_button=page.locator(
            "[data-test='search-reset']"
        )

        self.sort_dropdown=page.locator(
            "[data-test='sort']"
        )

        self.cards=page.locator(
            "a[data-test^='product-']"
        )


    def wait_for_products(self):

        expect(self.names.first).to_be_visible(
            timeout=60000
        )


    def get_names(self):

        return [
            name.strip()
            for name in self.names.all_text_contents()
        ]


    def get_prices(self):

        return [
            Decimal(price.replace("$","").replace(",","").strip())
            for price in self.prices.all_text_contents()
        ]


    def search(self,keyword):

        self.search_input.fill(keyword)

        with self.page.expect_response(
            lambda r: (
                urlsplit(r.url).hostname==
                "api.practicesoftwaretesting.com"
                and urlsplit(r.url).path=="/products/search"
            ),
            timeout=60000
        ) as response_info:

            self.search_button.click()

        return response_info.value


    def sort(self,value):

        with self.page.expect_response(
            lambda r: (
                urlsplit(r.url).hostname==
                "api.practicesoftwaretesting.com"
                and urlsplit(r.url).path=="/products"
            ),
            timeout=60000
        ) as response_info:

            self.sort_dropdown.select_option(value)

        return response_info.value


    def open_first_product(self):

        self.cards.first.click()
