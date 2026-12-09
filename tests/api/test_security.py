import os
import pytest
import requests

pytestmark=[
    pytest.mark.api,
    pytest.mark.full
]


@pytest.mark.parametrize(
    "authorization",
    [
        "Bearer invalid-test-token",
        "InvalidAuthorizationHeader"
    ],
    ids=["invalid_token","malformed_header"]
)
def test_invalid_authorization_rejected(authorization):

    api_url=os.getenv("API_URL").rstrip("/")

    response=requests.get(
        api_url+"/users/me",
        headers={
            "Authorization":authorization
        },
        timeout=30,
        verify=True,
        allow_redirects=False
    )

    assert response.status_code==401


def test_authenticated_session_isolation(
    authenticated_api,credentials
):

    email,_=credentials

    response=authenticated_api.get("/users/me")

    assert response.status_code==200

    assert response.json()["email"]==email

    api_url=os.getenv("API_URL").rstrip("/")

    with requests.Session() as session:

        response=session.get(
            api_url+"/users/me",
            timeout=30,
            verify=True,
            allow_redirects=False
        )

        assert response.status_code==401

    response=authenticated_api.get("/users/me")

    assert response.status_code==200
