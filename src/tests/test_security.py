from datetime import date
from unittest.mock import patch

import src.app as app_module
import pyotp
import qrcode
from cryptography.fernet import Fernet

from src.auth import encrypt_totp_secret
from src.db import connect, init_db
from src.seed import print_totp_qr, seed


def test_pages_require_sign_in(client) -> None:
    for url in ("/", "/loans", "/loans/1"):
        response = client.get(url)
        assert response.status_code == 302
        assert response.headers["Location"].endswith("/login")


def test_wrong_password_is_refused_without_revealing_which_part_failed(client, login) -> None:
    response = login("leon", "not-the-password")

    assert "Wrong username or password." in response.get_data(as_text=True)
    assert client.get("/").status_code == 302


def test_unknown_user_gets_the_same_message(client, login) -> None:
    response = login("nobody", "whatever")

    assert "Wrong username or password." in response.get_data(as_text=True)


def test_password_alone_does_not_authenticate(client) -> None:
    with client.session_transaction() as session:
        session["csrf"] = "test-token"

    response = client.post(
        "/login",
        data={"username": "leon", "password": "pw-leon", "csrf_token": "test-token"},
    )

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/login/totp")
    with client.session_transaction() as session:
        assert "pending_user_id" in session
        assert "user_id" not in session
    assert client.get("/").status_code == 302


def test_invalid_totp_code_does_not_authenticate(client) -> None:
    with client.session_transaction() as session:
        session["csrf"] = "test-token"
    client.post(
        "/login",
        data={"username": "leon", "password": "pw-leon", "csrf_token": "test-token"},
    )

    with client.session_transaction() as session:
        token = session["csrf"]
    response = client.post(
        "/login/totp",
        data={"code": "invalid", "csrf_token": token},
    )

    assert response.status_code == 200
    assert "Invalid verification code." in response.get_data(as_text=True)
    assert client.get("/").status_code == 302


def test_totp_page_requires_csrf_token(client) -> None:
    with client.session_transaction() as session:
        session["csrf"] = "test-token"
    client.post(
        "/login",
        data={"username": "leon", "password": "pw-leon", "csrf_token": "test-token"},
    )

    assert client.post("/login/totp", data={"code": "123456"}).status_code == 400


def test_post_without_the_csrf_token_is_refused(client, login) -> None:
    login("leon")

    assert client.post("/loans", data={"cart": "2500", "term": "6"}).status_code == 400
    assert client.post("/logout").status_code == 400


def test_sign_out_ends_the_session(client, login, post) -> None:
    login("leon")

    post("/logout")

    assert client.get("/").status_code == 302


def test_passwords_are_stored_hashed(client) -> None:
    connection = connect(app_module.app.config["DATABASE"])
    hashes = [row["password_hash"] for row in connection.execute("SELECT * FROM users")]
    connection.close()

    assert all(value.startswith(("scrypt:", "pbkdf2:")) for value in hashes)
    assert not any("pw-" in value for value in hashes)


def test_cross_user_isolation(client, login, post) -> None:
    login("leon")
    post("/loans", cart="2500", term="6")
    assert client.get("/loans/1").status_code == 200

    post("/logout")
    login("ana")

    assert client.get("/loans/1").status_code == 404
    assert post("/loans/1/installments/1/paid").status_code == 404
    assert post("/loans/1/installments/1/late").status_code == 404
    page = client.get("/loans").get_data(as_text=True)
    assert "/loans/1" not in page
    assert "You have no loans yet" in page


def test_seed_creates_two_users_and_a_defaulted_loan(tmp_path) -> None:
    path = str(tmp_path / "seeded.db")
    today = date(2026, 11, 16)
    encryption_key = Fernet.generate_key().decode("ascii")
    totp_secrets = {"leon": pyotp.random_base32(), "ana": pyotp.random_base32()}

    assert seed(
        path, today, {"leon": "x-leon", "ana": "x-ana"}, totp_secrets, encryption_key
    )
    assert not seed(
        path, today, {"leon": "y", "ana": "y"}, totp_secrets, encryption_key
    )

    connection = connect(path)
    users = [
        row["username"]
        for row in connection.execute("SELECT username FROM users ORDER BY id")
    ]
    stored_secrets = {
        row["username"]: row["totp_secret"]
        for row in connection.execute("SELECT username, totp_secret FROM users")
    }
    loans_by_user = connection.execute(
        "SELECT u.username, l.status FROM loans l JOIN users u ON u.id = l.user_id "
        "ORDER BY l.id"
    ).fetchall()
    connection.close()

    assert users == ["leon", "ana"]
    assert all(
        stored_secrets[username] != secret
        for username, secret in totp_secrets.items()
    )
    assert [(row["username"], row["status"]) for row in loans_by_user] == [
        ("ana", "defaulted"), ("ana", "active"),
    ]


def test_database_migration_adds_totp_secret_column(tmp_path) -> None:
    path = str(tmp_path / "legacy.db")
    connection = connect(path)
    connection.execute(
        "CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT NOT NULL)"
    )

    init_db(connection)

    columns = {row["name"] for row in connection.execute("PRAGMA table_info(users)")}
    assert "totp_secret" in columns
    connection.close()


def test_totp_setup_qr_contains_provisioning_uri_without_printing_secret(capsys) -> None:
    secret = pyotp.random_base32()
    captured_uri = None

    def capture_qr_data(qr, **_kwargs):
        nonlocal captured_uri
        captured_uri = "".join(
            item.data.decode("utf-8")
            if isinstance(item.data, bytes)
            else item.data
            for item in qr.data_list
        )

    with patch.object(qrcode.QRCode, "print_ascii", capture_qr_data):
        print_totp_qr("leon", secret)

    output = capsys.readouterr().out
    assert captured_uri is not None
    assert captured_uri.startswith("otpauth://totp/PagaFacil:leon?")
    assert f"secret={secret}" in captured_uri
    assert "issuer=PagaFacil" in captured_uri
    assert secret not in output
