import uuid
import secrets
import requests


def generate_credentials():

    unique_id=uuid.uuid4().hex[:16]

    email=f"automation-{unique_id}@example.com"

    password="Aa1!"+secrets.token_hex(12)

    return email,password


def create_test_account(api_url):

    api_url=api_url.rstrip("/")

    assert api_url=="https://api.practicesoftwaretesting.com", \
        "Automatic registration restricted to Toolshop demo"

    email,password=generate_credentials()

    payload={
        "first_name":"Automation",
        "last_name":"Tester",
        "email":email,
        "password":password,
        "dob":"2000-01-01",
        "phone":"2025550100",
        "address":{
            "street":"Test Street",
            "house_number":"123",
            "city":"New York",
            "state":"New York",
            "country":"US",
            "postal_code":"10001"
        }
    }

    with requests.Session() as session:

        print("Calling registration API...",flush=True)
        response=session.post(
            api_url+"/users/register",
            json=payload,
            timeout=(15,60),
            verify=True,
            allow_redirects=False
        )

        assert response.status_code==201, (
            f"Registration failed: HTTP {response.status_code}"
        )

        assert response.json().get("id"), \
            "Registered user ID missing"

        print("Automatic registration: PASS")

        print("Calling login API...",flush=True)
        response=session.post(
            api_url+"/users/login",
            json={
                "email":email,
                "password":password
            },
            timeout=(15,60),
            verify=True,
            allow_redirects=False
        )

        assert response.status_code==200, (
            f"Generated account login failed: HTTP {response.status_code}"
        )

        token=response.json().get("access_token")

        assert isinstance(token,str) and token.strip()

        print("Calling profile API...",flush=True)
        response=session.get(
            api_url+"/users/me",
            headers={
                "Authorization":f"Bearer {token}"
            },
            timeout=(15,60),
            verify=True
        )

        assert response.status_code==200

        assert response.json().get("email")==email

        print("Generated account authentication: PASS")
        print("Generated account profile: PASS")

    return email,password
