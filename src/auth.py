def login(username, password):
    if not username or not password:
        return "EMPTY_CREDENTIALS"

    if username != "admin":
        return "INVALID_USER"

    if password != "1234":
        return "INVALID_PASSWORD"

    return "SUCCESS"
