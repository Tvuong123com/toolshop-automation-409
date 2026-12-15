"""UI - authentication validation and error handling."""
import re

import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage

pytestmark = pytest.mark.ui


@pytest.mark.smoke
def test_login_unknown_email_shows_invalid_credentials(page):
    """Goal: invalid credentials are rejected without using shared accounts.
    Precondition: an e-mail with no registered account.
    Expected: 'Invalid email or password' is shown and URL ends with /auth/login."""
    login = LoginPage(page).open().login("nobody-here@example.com", "Wrong-Password-123")
    expect(login.error).to_contain_text("Invalid email or password")
    expect(page).to_have_url(re.compile(r"/auth/login$"))


@pytest.mark.regression
def test_login_empty_form_shows_required_errors(page):
    """Goal: client-side validation on empty login submission.
    Precondition: none.
    Expected: 'Email is required' and 'Password is required' are shown."""
    login = LoginPage(page).open()
    login.submit_button.click()
    expect(page).to_have_url(re.compile(r"/auth/login$"))
    expect(login.email_error).to_have_text("Email is required")
    expect(login.password_error).to_have_text("Password is required")
