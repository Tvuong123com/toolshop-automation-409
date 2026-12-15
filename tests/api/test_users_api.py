"""Sprint 2 - Users API tests."""
import pytest

from conftest import new_email, strong_password

pytestmark = [pytest.mark.api, pytest.mark.regression]


def test_register_empty_body_returns_422_with_field_errors(api):
    """Goal: server-side validation on user registration.
    Precondition: none.
    Expected: status 422 and field error lists for 'email' and 'password'."""
    response = api.post("/users/register", data={})
    assert response.status == 422, response.text()
    errors = response.json()
    assert "email" in errors and "password" in errors, errors


def test_register_response_does_not_expose_password(api):
    """Goal: verify registration API does not echo back the password field.
    Precondition: unique generated email and strong password.
    Expected: status 201 and 'password' key is absent from response JSON."""
    email = new_email()
    password = strong_password()
    response = api.post(
        "/users/register",
        data={
            "first_name": "An",
            "last_name": "Nguyen",
            "dob": "1999-05-10",
            "phone": "0901234567",
            "email": email,
            "password": password,
            "address": {
                "street": "123 Le Loi",
                "city": "Ho Chi Minh",
                "state": "SG",
                "country": "VN",
                "postal_code": "700000",
            },
        },
    )
    assert response.status == 201, response.text()
    body = response.json()
    assert "password" not in body, f"the response returns the password field: {body.get('password')!r}"
    assert body.get("email") == email


def test_login_with_own_account_returns_bearer_token(api, test_user):
    """Goal: verify POST /users/login returns a valid Bearer access token.
    Precondition: test_user registered via session fixture.
    Expected: status 200, non-empty access_token and token_type 'bearer'."""
    response = api.post(
        "/users/login",
        data={"email": test_user["email"], "password": test_user["password"]},
    )
    assert response.status == 200, response.text()
    body = response.json()
    assert body.get("access_token"), body
    assert body.get("token_type", "").lower() == "bearer", body


def test_users_me_with_token_returns_own_profile(api, auth_headers, test_user):
    """Goal: bearer token grants access to personal profile.
    Precondition: user registered and logged in via auth_headers fixture.
    Expected: status 200 and email matches registered account."""
    response = api.get("/users/me", headers=auth_headers)
    assert response.status == 200, response.text()
    assert response.json()["email"] == test_user["email"]
