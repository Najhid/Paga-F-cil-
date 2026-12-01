from datetime import date

import pyotp
import pytest
from cryptography.fernet import Fernet
from werkzeug.security import generate_password_hash

import src.app as app_module
from src.auth import decrypt_totp_secret, encrypt_totp_secret
from src.config import DECLARED_MONTHLY_INCOME, MERCHANT_FEE_RATE
from src.db import connect, init_db

TODAY = date(2026, 11, 16)
TEST_TOTP_ENCRYPTION_KEY = Fernet.generate_key().decode("ascii")
TEST_TOTP_SECRETS = {
    "leon": pyotp.random_base32(),
    "ana": pyotp.random_base32(),
}


@pytest.fixture
def client(tmp_path, monkeypatch):
    path = str(tmp_path / "test.db")
    app_module.app.config.update(
        DATABASE=path,
        TESTING=True,
        TOTP_ENCRYPTION_KEY=TEST_TOTP_ENCRYPTION_KEY,
    )
    monkeypatch.setattr(app_module, "get_today", lambda: TODAY)
    connection = connect(path)
    init_db(connection)
    connection.execute(
        "INSERT INTO merchants (name, fee_rate) VALUES ('Campus Bookstore', ?)",
        (str(MERCHANT_FEE_RATE),),
    )
    for username, name, income in (
        ("leon", "León Lara", str(DECLARED_MONTHLY_INCOME)),
        ("ana", "Ana Mora", "8000.00"),
    ):
        connection.execute(
            "INSERT INTO users (username, display_name, password_hash, totp_secret, "
            "declared_monthly_income, credit_limit) VALUES (?, ?, ?, ?, ?, '6500.00')",
            (
                username,
                name,
                generate_password_hash(f"pw-{username}"),
                encrypt_totp_secret(
                    TEST_TOTP_SECRETS[username], TEST_TOTP_ENCRYPTION_KEY
                ),
                income,
            ),
        )
    connection.commit()
    connection.close()
    return app_module.app.test_client()


@pytest.fixture
def login(client, post):
    def _login(username: str, password: str | None = None):
        with client.session_transaction() as session:
            session["csrf"] = "test-token"
        response = client.post(
            "/login",
            data={
                "username": username,
                "password": password if password is not None else f"pw-{username}",
                "csrf_token": "test-token",
            },
        )
        if response.status_code == 302 and response.headers["Location"].endswith(
            "/login/totp"
        ):
            connection = connect(app_module.app.config["DATABASE"])
            row = connection.execute(
                "SELECT totp_secret FROM users WHERE username = ?", (username,)
            ).fetchone()
            connection.close()
            secret = decrypt_totp_secret(
                row["totp_secret"], TEST_TOTP_ENCRYPTION_KEY
            )
            response = post("/login/totp", code=pyotp.TOTP(secret).now())
        return response

    return _login


@pytest.fixture
def post(client):
    def _post(url: str, **data):
        with client.session_transaction() as session:
            token = session.get("csrf", "")
        return client.post(url, data={"csrf_token": token, **data})

    return _post
