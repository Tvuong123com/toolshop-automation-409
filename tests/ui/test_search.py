"""UI - product search, sorting, and catalogue pagination."""
import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage

pytestmark = pytest.mark.ui


@pytest.mark.smoke
def test_search_keyword_shows_only_matching_products(page):
    """Goal: search filters the product grid by keyword.
    Precondition: none.
    Expected: caption mentions 'pliers' and every displayed product name contains 'pliers'."""
    home = HomePage(page).open().search("pliers")
    expect(home.search_completed).to_be_visible()
    expect(home.search_caption).to_contain_text("pliers")
    names = home.product_names.all_inner_texts()
    assert names, "search returned no products"
    assert all("pliers" in n.lower() for n in names), names


@pytest.mark.regression
def test_search_unknown_keyword_shows_no_results_message(page):
    """Goal: empty search state when no products match.
    Precondition: none.
    Expected: 'There are no products found.' is shown with 0 product cards."""
    home = HomePage(page).open().search("zzz-no-such-tool")
    expect(home.no_results).to_have_text("There are no products found.")
    expect(home.product_names).to_have_count(0)


@pytest.mark.regression
@pytest.mark.parametrize("order", ["price,asc", "price,desc"])
def test_sort_by_price_orders_products(page, order):
    """Goal: sorting orders products by price ascending or descending.
    Precondition: none.
    Expected: prices on the first page match the chosen sort direction."""
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()
    home.sort_by(order)
    expect(home.sorting_completed).to_be_visible()
    prices = home.prices()
    assert prices == sorted(prices, reverse=order.endswith("desc")), prices


@pytest.mark.regression
def test_catalogue_next_page_shows_other_products(page, api):
    """Goal: the whole catalogue is browsable across pages.
    Precondition: the API reports more than one page of products.
    Expected: clicking next page loads a different set of products."""
    meta = api.get("/products", params={"page": 1}).json()
    assert meta["total"] > meta["per_page"], "precondition: catalogue fits on one page"
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()
    first_page = home.product_names.all_inner_texts()
    home.go_to_next_page()
    expect(home.product_names.first).not_to_have_text(first_page[0])
