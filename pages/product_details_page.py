from decimal import Decimal
from playwright.sync_api import expect


class ProductDetailsPage:

    def __init__(self,page):

        self.page=page

        self.name=page.locator(
            "[data-test='product-name']"
        )

        self.price=page.locator(
            "[data-test='unit-price']"
        )

        self.quantity=page.locator(
            "[data-test='quantity']"
        )

        self.increase_button=page.locator(
            "[data-test='increase-quantity']"
        )

        self.decrease_button=page.locator(
            "[data-test='decrease-quantity']"
        )

        self.add_to_cart_button=page.locator(
            "[data-test='add-to-cart']"
        )


    def wait_until_loaded(self):

        expect(self.quantity).to_be_visible(
            timeout=60000
        )


    def get_name(self):

        return self.name.inner_text().strip()


    def get_price(self):

        return Decimal(self.price.inner_text().strip())


    def get_quantity(self):

        return int(self.quantity.input_value())


    def increase_quantity(self):

        self.increase_button.click()


    def decrease_quantity(self):

        self.decrease_button.click()


    def add_to_cart(self):

        self.add_to_cart_button.click()
