
import pytest

from uuid import uuid4
from playwright.sync_api import expect

BASE_URL = "http://localhost:8000"


def new_user():
    suffix = uuid4().hex[:10]

    return {
        "username": f"user_{suffix}",
        "email": f"{suffix}@example.com",
        "password": "SecurePassword123!",
    }


@pytest.mark.e2e
def test_register_success(page, fastapi_server):
    user = new_user()

    page.goto(f"{BASE_URL}/register")

    page.fill("#username", user["username"])
    page.fill("#email", user["email"])
    page.fill("#password", user["password"])
    page.fill("#confirm-password", user["password"])

    with page.expect_response(
        lambda response: response.url == f"{BASE_URL}/register"
        and response.request.method == "POST"
    ) as response_info:
        page.click("button[type='submit']")

    assert response_info.value.status == 201

    expect(page.locator("#message")).to_have_text(
        "Registration successful!"
    )


@pytest.mark.e2e
def test_login_success(page, fastapi_server):
    user = new_user()

    response = page.request.post(
        f"{BASE_URL}/register",
        data=user,
    )

    assert response.status == 201

    page.goto(f"{BASE_URL}/login")

    page.fill("#email", user["email"])
    page.fill("#password", user["password"])

    with page.expect_response(
        lambda response: response.url == f"{BASE_URL}/login"
        and response.request.method == "POST"
    ) as response_info:
        page.click("button[type='submit']")

    assert response_info.value.status == 200

    expect(page.locator("#message")).to_have_text(
        "Login successful!"
    )

    expect(page.locator("#user-info")).to_have_text(
        f"Welcome, {user['username']}"
    )

    token = page.evaluate(
        "localStorage.getItem('access_token')"
    )

    assert token is not None
    assert len(token.split(".")) == 3

    response = page.request.get(
        f"{BASE_URL}/me",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status == 200
    assert response.json()["email"] == user["email"]


@pytest.mark.e2e
def test_register_short_password(page, fastapi_server):
    user = new_user()

    page.goto(f"{BASE_URL}/register")

    page.fill("#username", user["username"])
    page.fill("#email", user["email"])
    page.fill("#password", "123")
    page.fill("#confirm-password", "123")

    page.click("button[type='submit']")

    expect(page.locator("#message")).to_have_text(
        "Password must be at least 8 characters."
    )


@pytest.mark.e2e
def test_login_wrong_password(page, fastapi_server):
    user = new_user()

    response = page.request.post(
        f"{BASE_URL}/register",
        data=user,
    )

    assert response.status == 201

    page.goto(f"{BASE_URL}/login")

    page.fill("#email", user["email"])
    page.fill("#password", "WrongPassword123!")

    with page.expect_response(
        lambda response: response.url == f"{BASE_URL}/login"
        and response.request.method == "POST"
    ) as response_info:
        page.click("button[type='submit']")

    assert response_info.value.status == 401

    expect(page.locator("#message")).to_have_text(
        "Invalid email or password"
    )

    token = page.evaluate(
        "localStorage.getItem('access_token')"
    )

    assert token is None
