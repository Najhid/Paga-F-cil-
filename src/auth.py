import pyotp
from cryptography.fernet import Fernet, InvalidToken


def _fernet(key: str | None) -> Fernet:
    if not key:
        raise RuntimeError("Set TOTP_ENCRYPTION_KEY before using TOTP accounts.")
    try:
        return Fernet(key.encode("ascii"))
    except (UnicodeEncodeError, ValueError) as error:
        raise RuntimeError("TOTP_ENCRYPTION_KEY must be a valid Fernet key.") from error


def encrypt_totp_secret(secret: str, key: str | None) -> str:
    return _fernet(key).encrypt(secret.encode("ascii")).decode("ascii")


def decrypt_totp_secret(encrypted_secret: str, key: str | None) -> str:
    try:
        return _fernet(key).decrypt(encrypted_secret.encode("ascii")).decode("ascii")
    except InvalidToken as error:
        raise RuntimeError(
            "Could not decrypt the TOTP secret. Check TOTP_ENCRYPTION_KEY."
        ) from error


def verify_totp(secret: str, code: str) -> bool:
    if len(code) != 6 or not code.isascii() or not code.isdecimal():
        return False
    return pyotp.TOTP(secret).verify(code, valid_window=1)
