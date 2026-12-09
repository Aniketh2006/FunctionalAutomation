import pytest
from playwright.sync_api import expect

pytestmark=[
    pytest.mark.ui,
    pytest.mark.quick,
    pytest.mark.full
]


def test_login_form_displays_required_elements(login_page):

    expect(login_page.email).to_be_visible()

    expect(login_page.password).to_be_visible()

    expect(login_page.login_button).to_be_visible()


def test_password_field_masks_input(login_page):

    expect(login_page.password).to_have_attribute(
        "type","password"
    )


def test_login_fields_accept_input(login_page):

    login_page.email.fill("example@example.com")

    login_page.password.fill("DummyPassword123")

    expect(login_page.email).to_have_value(
        "example@example.com"
    )

    expect(login_page.password).to_have_value(
        "DummyPassword123"
    )


def test_register_link_opens_registration_page(login_page):

    login_page.register_link.click()

    expect(login_page.page).to_have_url(
        login_page.base_url+"/auth/register",
        timeout=30000
    )


def test_forgot_password_link_opens_recovery_page(login_page):

    login_page.forgot_password_link.click()

    expect(login_page.page).to_have_url(
        login_page.base_url+"/auth/forgot-password",
        timeout=30000
    )


def test_valid_login_opens_account(login_page,credentials):

    email,password=credentials

    login_page.login(email,password)

    expect(login_page.page).to_have_url(
        login_page.base_url+"/account",
        timeout=60000
    )

    expect(
        login_page.page.get_by_role(
            "heading",name="My account",exact=True
        )
    ).to_be_visible(timeout=30000)


def test_wrong_password_displays_error(login_page,credentials):

    email,password=credentials

    login_page.login(email,"WrongDemoPassword123!")

    expect(
        login_page.page.get_by_text(
            "Invalid email or password",exact=True
        )
    ).to_be_visible(timeout=30000)

    expect(login_page.page).to_have_url(
        login_page.base_url+"/auth/login"
    )


@pytest.mark.parametrize(
    "email,password,field",
    [
        ("","DummyPassword123","email"),
        ("example@example.com","","password")
    ],
    ids=["missing_email","missing_password"]
)
def test_missing_credentials_displays_validation(
    login_page,email,password,field
):

    login_page.login(email,password)

    if field=="email":

        expect(login_page.email_error).to_have_text(
            "Email is required"
        )

    else:

        expect(login_page.password_error).to_have_text(
            "Password is required"
        )

    expect(login_page.page).to_have_url(
        login_page.base_url+"/auth/login"
    )
