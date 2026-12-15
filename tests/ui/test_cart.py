"""UI - shopping cart calculations and navigation."""
import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage

pytestmark = pytest.mark.ui


@pytest.mark.smoke
def test_cart_line_price_equals_unit_price_times_quantity(page):
    """Goal: cart arithmetic computes line total and cart total accurately.
    Precondition: empty cart (new context per test).
    Expected: line price = unit price x 2 and total = sum of the lines."""
    product = HomePage(page).open().open_product("Combination Pliers")
    unit = product.price()
    product.add_to_cart(quantity=2)
    expect(product.cart_quantity).to_have_text("2")
    cart = product.go_to_cart()
    expect(cart.product_titles).to_have_count(1)
    assert cart.line_totals() == [pytest.approx(unit * 2)], f"unit {unit}, lines {cart.line_totals()}"
    assert cart.total_value() == pytest.approx(sum(cart.line_totals()))


@pytest.mark.regression
def test_cart_continue_shopping_returns_to_product_list(page):
    """Goal: shopper can return to the product catalogue from the cart.
    Precondition: one product added to the cart.
    Expected: after 'Continue Shopping' the product grid is visible again."""
    product = HomePage(page).open().open_product("Hammer").add_to_cart()
    expect(product.cart_quantity).to_have_text("1")
    cart = product.go_to_cart()
    expect(cart.product_titles.first).to_have_text("Hammer")
    cart.continue_shopping.click()
    expect(HomePage(page).product_names.first).to_be_visible()
