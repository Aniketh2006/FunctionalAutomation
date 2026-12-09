import pytest
from playwright.sync_api import expect

pytestmark=[
    pytest.mark.ui,
    pytest.mark.quick,
    pytest.mark.full
]


def test_product_listing_displays_products(products_page):

    names=products_page.get_names()

    assert len(names)>0

    assert all(name for name in names)


def test_product_prices_are_positive(products_page):

    prices=products_page.get_prices()

    assert len(prices)>0

    assert len(prices)==len(products_page.get_names())

    assert all(price>0 for price in prices)


@pytest.mark.parametrize(
    "option,reverse",
    [
        ("price,asc",False),
        ("price,desc",True)
    ],
    ids=["low_to_high","high_to_low"]
)
def test_products_sorted_by_price(
    products_page,option,reverse
):

    response=products_page.sort(option)

    assert response.status==200

    products_page.wait_for_products()

    products_page.page.wait_for_function(
        """reverse => {
            const prices = Array.from(
                document.querySelectorAll(
                    '[data-test="product-price"]'
                )
            ).map(e => Number(
                e.textContent.replace(/[$,]/g,"").trim()
            ));

            return prices.length > 1 &&
                prices.every((p,i) =>
                    i===0 || (
                        reverse ?
                        prices[i-1]>=p :
                        prices[i-1]<=p
                    )
                );
        }""",
        arg=reverse,
        timeout=30000
    )

    prices=products_page.get_prices()

    assert len(prices)>1

    assert prices==sorted(prices,reverse=reverse)


@pytest.mark.parametrize(
    "option,reverse",
    [
        ("name,asc",False),
        ("name,desc",True)
    ],
    ids=["a_to_z","z_to_a"]
)
def test_products_sorted_by_name(
    products_page,option,reverse
):

    response=products_page.sort(option)

    assert response.status==200

    products_page.wait_for_products()

    products_page.page.wait_for_function(
        """reverse => {
            const names = Array.from(
                document.querySelectorAll(
                    '[data-test="product-name"]'
                )
            ).map(e => e.textContent.trim().toLowerCase());

            return names.length > 1 &&
                names.every((n,i) =>
                    i===0 || (
                        reverse ?
                        names[i-1]>=n :
                        names[i-1]<=n
                    )
                );
        }""",
        arg=reverse,
        timeout=30000
    )

    names=products_page.get_names()

    assert len(names)>1

    assert names==sorted(
        names,
        key=str.casefold,
        reverse=reverse
    )


def test_hammer_search_returns_matching_products(products_page):

    response=products_page.search("Hammer")

    assert response.status==200

    data=response.json()["data"]

    assert len(data)>0

    expected_names=[
        product["name"].strip()
        for product in data
    ]

    assert all(
        "hammer" in name.lower()
        for name in expected_names
    )

    expect(products_page.names).to_have_text(
        expected_names,
        timeout=30000
    )

    actual_names=products_page.get_names()

    assert actual_names==expected_names


def test_unknown_product_search_returns_no_products(products_page):

    response=products_page.search(
        "nonexistenttoolxyz987654"
    )

    assert response.status==200

    data=response.json()["data"]

    assert len(data)==0

    expect(products_page.names).to_have_count(
        0,
        timeout=30000
    )

    expect(
        products_page.page.get_by_text(
            "Searched for: nonexistenttoolxyz987654",
            exact=True
        )
    ).to_be_visible(timeout=30000)


def test_category_filter_returns_matching_products(products_page,api):

    from urllib.parse import urlsplit

    response=api.get("/categories/tree")

    assert response.status_code==200

    def find_categories(data):

        matches=[]

        if isinstance(data,list):

            for item in data:
                matches.extend(find_categories(item))

        elif isinstance(data,dict):

            if str(data.get("name","")).lower()=="hammer":

                if data.get("id"):
                    matches.append(data["id"])

            for value in data.values():

                if isinstance(value,(dict,list)):
                    matches.extend(find_categories(value))

        return matches

    category_ids=set(find_categories(response.json()))

    assert len(category_ids)==1,"Expected one Hammer category"

    category_id=next(iter(category_ids))

    category=products_page.page.locator(
        f"[data-test='category-{category_id}']"
    )

    with products_page.page.expect_response(
        lambda r: (
            urlsplit(r.url).hostname==
            "api.practicesoftwaretesting.com"
            and urlsplit(r.url).path=="/products"
            and category_id in (r.request.post_data or "")
        ),
        timeout=60000
    ) as response_info:

        category.check()

    response=response_info.value

    assert response.status==200

    data=response.json()["data"]

    assert len(data)>0

    assert all(
        product["category"]["id"]==category_id
        for product in data
    )

    expected_names=[
        product["name"].strip()
        for product in data
    ]

    expect(category).to_be_checked()

    expect(products_page.names).to_have_text(
        expected_names,
        timeout=30000
    )


def test_product_details_match_selected_product(products_page):

    name=products_page.get_names()[0]

    price=products_page.get_prices()[0]

    href=products_page.cards.first.get_attribute("href")

    assert href and href.startswith("/product/")

    products_page.open_first_product()

    page=products_page.page

    page.wait_for_url("**/product/**",timeout=60000)

    from urllib.parse import urlsplit

    assert urlsplit(page.url).path==href

    expect(
        page.locator("[data-test='product-name']")
    ).to_have_text(name,timeout=30000)

    expect(
        page.locator("[data-test='unit-price']")
    ).to_have_text(str(price))

    expect(
        page.locator("[data-test='product-description']")
    ).to_be_visible()

    expect(
        page.locator("[data-test='quantity']")
    ).to_have_value("1")
