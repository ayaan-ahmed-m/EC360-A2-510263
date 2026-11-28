import hashlib, os

users = {}

def register_user(email, password):
    if email in users:
        raise ValueError("An account with this email already exists")
    salt = os.urandom(16)
    hashed = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 100000)
    users[email] = {"salt": salt, "hash": hashed, "verified": False}
    return users[email]