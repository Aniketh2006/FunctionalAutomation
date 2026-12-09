from playwright.sync_api import expect


class CheckoutPage:

    def __init__(self,page):

        self.page=page

        self.proceed_to_billing=page.locator(
            "[data-test='proceed-2']"
        )

        self.proceed_to_payment=page.locator(
            "[data-test='proceed-3']"
        )

        self.country=page.locator(
            "[data-test='country']"
        )

        self.payment_method=page.locator(
            "[data-test='payment-method']"
        )

        self.finish_button=page.locator(
            "[data-test='finish']"
        )


    def open_billing(self):

        self.proceed_to_billing.click()

        expect(self.country).to_be_visible(
            timeout=30000
        )


    def fill_billing_address(self):

        self.country.select_option(value="US")

        fields={
            "postal_code":"10001",
            "house_number":"123",
            "street":"Test Street",
            "city":"New York",
            "state":"New York"
        }

        for field,value in fields.items():

            self.page.locator(
                f"[data-test='{field}']"
            ).fill(value)

        self.page.locator(
            "[data-test='state']"
        ).press("Tab")


    def open_payment(self):

        expect(
            self.proceed_to_payment
        ).to_be_enabled(timeout=30000)

        self.proceed_to_payment.click()

        expect(
            self.payment_method
        ).to_be_visible(timeout=30000)


    def get_payment_methods(self):

        return self.payment_method.locator(
            "option"
        ).evaluate_all(
            "(options)=>options.map(o=>o.value)"
        )
