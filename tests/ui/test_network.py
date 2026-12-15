"""Sprint 2 - Network interception and mocking tests."""
import json
import re

import pytest
from playwright.sync_api import expect

from pages.home_page import PRODUCT_LIST, HomePage

pytestmark = [pytest.mark.ui, pytest.mark.regression]

EMPTY_PAGE = {
    "current_page": 1,
    "data": [],
    "from": None,
    "last_page": 1,
    "per_page": 9,
    "to": None,
    "total": 0,
}


def test_home_without_images_still_lists_products(page):
    """Goal: verify the product catalogue works without image assets.
    Precondition: none.
    Expected: product names visible and image requests aborted."""
    blocked = []

    def block(route):
        blocked.append(route.request.url)
        route.abort()

    page.route(re.compile(r"\.(png|jpe?g|webp|avif|svg)(\?.*)?$"), block)
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()
    assert blocked, "no image request was blocked"


def test_home_with_empty_product_list_shows_no_results(page):
    """Goal: verify empty state of product grid when API returns no items.
    Precondition: product list API intercepted and mocked with EMPTY_PAGE.
    Expected: 'There are no products found.' message and 0 product cards."""
    page.route(
        PRODUCT_LIST,
        lambda route: route.fulfill(
            status=200, content_type="application/json", body=json.dumps(EMPTY_PAGE)
        ),
    )
    home = HomePage(page).open()
    expect(home.no_results).to_have_text("There are no products found.")
    expect(home.product_names).to_have_count(0)


def test_home_when_product_api_fails_page_stays_usable(page):
    """Goal: verify home page remains usable when product API returns HTTP 500.
    Precondition: product list API intercepted and mocked with HTTP 500.
    Expected: navigation bar stays visible and 0 product cards are rendered."""
    page.route(
        PRODUCT_LIST,
        lambda route: route.fulfill(
            status=500, content_type="application/json", body='{"message": "error"}'
        ),
    )
    home = HomePage(page).open()
    expect(home.nav_home).to_be_visible()
    expect(home.nav_sign_in).to_be_visible()
    expect(home.product_names).to_have_count(0)
