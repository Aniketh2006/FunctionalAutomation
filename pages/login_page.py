from playwright.sync_api import expect


class LoginPage:

    def __init__(self,page,base_url):

        self.page=page
        self.base_url=base_url.rstrip("/")

        self.email=page.locator("[data-test='email']")

        self.password=page.locator("[data-test='password']")

        self.login_button=page.locator(
            "[data-test='login-submit']"
        )

        self.email_error=page.locator(
            "[data-test='email-error']"
        )

        self.password_error=page.locator(
            "[data-test='password-error']"
        )

        self.register_link=page.locator(
            "[data-test='register-link']"
        )

        self.forgot_password_link=page.locator(
            "[data-test='forgot-password-link']"
        )


    def open(self):

        self.page.goto(
            self.base_url+"/auth/login",
            wait_until="commit",
            timeout=90000
        )

        expect(self.email).to_be_visible(
            timeout=60000
        )


    def login(self,email,password):

        self.email.fill(email)
        self.password.fill(password)
        self.login_button.click()


    def submit_empty_form(self):

        self.login_button.click()
