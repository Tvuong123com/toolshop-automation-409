"""BDD - shopping flow from search to cart arithmetic verification."""
import pytest
from playwright.sync_api import expect
from pytest_bdd import given, parsers, scenario, then, when

from pages.home_page import HomePage

pytestmark = [pytest.mark.bdd, pytest.mark.ui, pytest.mark.regression]


@scenario("shopping.feature", "Find a product by search and add it to the cart")
def test_bdd_search_and_add_to_cart_calculates_line_total():
    """Goal: end-to-end flow from searching a tool to verifying cart line arithmetic.
    Precondition: none.
    Expected: cart badge matches quantity and line total equals unit price times quantity."""


@pytest.fixture
def flow_state():
    return {}


@given("I am on the Toolshop home page", target_fixture="home")
def open_home(page):
    return HomePage(page).open()


@when(parsers.parse('I search for "{keyword}"'))
def search_product(home, keyword):
    home.search(keyword)
    expect(home.search_completed).to_be_visible()


@when(parsers.parse('I open "{product_name}" and add {quantity:d} to the cart'))
def open_and_add_product(home, flow_state, product_name, quantity):
    product = home.open_product(product_name)
    flow_state["unit_price"] = product.price()
    product.add_to_cart(quantity=quantity)
    flow_state["product"] = product


@then(parsers.parse("the cart icon shows {quantity:d} items"))
def check_cart_badge(flow_state, quantity):
    product = flow_state["product"]
    expect(product.cart_quantity).to_have_text(str(quantity))


@then(parsers.parse("in the cart, the line total equals unit price times {quantity:d}"))
def check_cart_line_total(flow_state, quantity):
    cart = flow_state["product"].go_to_cart()
    expect(cart.product_titles).to_have_count(1)
    assert cart.line_totals() == [pytest.approx(flow_state["unit_price"] * quantity)]
    assert cart.total_value() == pytest.approx(sum(cart.line_totals()))
