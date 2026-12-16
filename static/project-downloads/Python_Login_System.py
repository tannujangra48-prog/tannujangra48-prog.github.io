<<<<<<< HEAD
"""Local login demo using salted PBKDF2 hashes; never use demo credentials in production."""

import getpass
import hashlib
import hmac
import secrets


def create_password_record(password):
    salt = secrets.token_bytes(16)
    password_hash = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt, 200_000
    )
    return salt, password_hash


def verify_password(password, salt, expected_hash):
    candidate_hash = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt, 200_000
    )
    return hmac.compare_digest(candidate_hash, expected_hash)


def main():
    demo_username = "demo"
    demo_salt, demo_hash = create_password_record("portfolio-demo")
    username = input("Username (demo): ").strip()
    password = getpass.getpass("Password (portfolio-demo): ")
    if username == demo_username and verify_password(password, demo_salt, demo_hash):
        print("Login successful.")
    else:
        print("Invalid username or password.")
    print("This is an in-memory learning example, not production authentication.")


if __name__ == "__main__":
    main()
=======
"""Local login demo using salted PBKDF2 hashes; never use demo credentials in production."""

import getpass
import hashlib
import hmac
import secrets


def create_password_record(password):
    salt = secrets.token_bytes(16)
    password_hash = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt, 200_000
    )
    return salt, password_hash


def verify_password(password, salt, expected_hash):
    candidate_hash = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt, 200_000
    )
    return hmac.compare_digest(candidate_hash, expected_hash)


def main():
    demo_username = "demo"
    demo_salt, demo_hash = create_password_record("portfolio-demo")
    username = input("Username (demo): ").strip()
    password = getpass.getpass("Password (portfolio-demo): ")
    if username == demo_username and verify_password(password, demo_salt, demo_hash):
        print("Login successful.")
    else:
        print("Invalid username or password.")
    print("This is an in-memory learning example, not production authentication.")


if __name__ == "__main__":
    main()
>>>>>>> origin/main
