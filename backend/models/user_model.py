def user_dict(username: str, email: str, hashed_password: str):
    return {
        "username": username,
        "email": email,
        "hashed_password": hashed_password,
    }
