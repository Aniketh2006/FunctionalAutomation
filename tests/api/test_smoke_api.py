import pytest

pytestmark=[
    pytest.mark.api,
    pytest.mark.quick,
    pytest.mark.full
]


def test_brands_api_returns_200(api):

    response=api.get("/brands")

    assert response.status_code==200

    data=response.json()

    assert data, "Brands response is empty"


def test_categories_api_returns_200(api):

    response=api.get("/categories/tree")

    assert response.status_code==200

    data=response.json()

    assert data, "Categories response is empty"


def test_user_profile_requires_authentication(api):

    response=api.get("/users/me")

    assert response.status_code==401
