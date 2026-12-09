import requests
import pytest


class APIClient:

    def __init__(self, base_url):

        self.base_url=base_url.rstrip("/")
        self.session=requests.Session()

        self.session.headers.update({
            "Accept":"application/json"
        })


    def request(self, method, endpoint, **kwargs):

        try:

            response=self.session.request(
                method,
                self.base_url+endpoint,
                timeout=30,
                verify=True,
                allow_redirects=False,
                **kwargs
            )

        except requests.exceptions.SSLError:

            pytest.exit(
                "SSL certificate error",
                returncode=2
            )

        except requests.exceptions.RequestException:

            pytest.exit(
                "API connectivity error",
                returncode=2
            )

        if response.status_code==429:

            pytest.exit(
                "Rate limit reached. Stop testing.",
                returncode=2
            )

        return response


    def get(self, endpoint, **kwargs):

        return self.request("GET",endpoint,**kwargs)


    def post(self, endpoint, **kwargs):

        return self.request("POST",endpoint,**kwargs)


    def put(self, endpoint, **kwargs):

        return self.request("PUT",endpoint,**kwargs)


    def patch(self, endpoint, **kwargs):

        return self.request("PATCH",endpoint,**kwargs)


    def delete(self, endpoint, **kwargs):

        return self.request("DELETE",endpoint,**kwargs)


    def set_token(self, token):

        self.session.headers["Authorization"]=f"Bearer {token}"


    def close(self):

        self.session.close()
