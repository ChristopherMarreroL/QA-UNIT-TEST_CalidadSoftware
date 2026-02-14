from src.auth import login

def test_login_success():
    assert login("admin", "1234") == "SUCCESS"

def test_empty_credentials():
    assert login("", "") == "EMPTY_CREDENTIALS"

def test_invalid_user():
    assert login("wrong", "1234") == "INVALID_USER"

def test_invalid_password():
    assert login("admin", "wrong") == "INVALID_PASSWORD"
