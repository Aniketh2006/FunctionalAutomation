import pytest

pytestmark=[
    pytest.mark.api,
    pytest.mark.full
]


@pytest.mark.quick
def test_valid_login_returns_access_token(api,credentials):

    email,password=credentials

    response=api.post(
        "/users/login",
        json={
            "email":email,
            "password":password
        }
    )

    assert response.status_code==200

    token=response.json().get("access_token")

    assert isinstance(token,str) and token.strip()


@pytest.mark.quick
def test_authenticated_profile_matches_customer(
    authenticated_api,credentials
):

    email,_=credentials

    response=authenticated_api.get("/users/me")

    assert response.status_code==200

    assert response.json().get("email")==email


def test_wrong_password_returns_401(api,credentials):

    email,_=credentials

    response=api.post(
        "/users/login",
        json={
            "email":email,
            "password":"WrongDemoPassword123!"
        }
    )

    assert response.status_code==401

    assert not response.json().get("access_token")
