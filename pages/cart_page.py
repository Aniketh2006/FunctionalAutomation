from decimal import Decimal
from playwright.sync_api import expect


class CartPage:

    def __init__(self,page):

        self.page=page

        self.cart_link=page.locator(
            "[data-test='nav-cart']"
        )

        self.cart_badge=page.locator(
            "[data-test='cart-quantity']"
        )

        self.product_title=page.locator(
            "[data-test='product-title']"
        )

        self.quantity=page.locator(
            "[data-test='product-quantity']"
        )

        self.unit_price=page.locator(
            "[data-test='product-price']"
        )

        self.line_price=page.locator(
            "[data-test='line-price']"
        )

        self.cart_total=page.locator(
            "[data-test='cart-total']"
        )

        self.continue_shopping_button=page.locator(
            "[data-test='continue-shopping']"
        )

        self.proceed_button=page.locator(
            "[data-test='proceed-1']"
        )


    def open(self):

        expect(self.cart_link).to_be_visible(
            timeout=30000
        )

        self.cart_link.click()

        expect(self.product_title.first).to_be_visible(
            timeout=60000
        )


    def get_product_name(self):

        return self.product_title.first.inner_text().strip()


    def get_quantity(self):

        return int(self.quantity.first.input_value())


    def get_unit_price(self):

        return self.parse_price(
            self.unit_price.first.inner_text()
        )


    def get_line_price(self):

        return self.parse_price(
            self.line_price.first.inner_text()
        )


    def get_cart_total(self):

        return self.parse_price(
            self.cart_total.inner_text()
        )


    def parse_price(self,value):

        return Decimal(
            value.replace("$","").replace(",","").strip()
        )


    def proceed_to_checkout(self):

        self.proceed_button.click()


    def continue_shopping(self):

        self.continue_shopping_button.click()
