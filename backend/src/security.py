from bcrypt import checkpw, gensalt, hashpw


def hash_password(plain_password: str) -> str:
    encoded = plain_password.encode(encoding="utf-8")
    hashed = hashpw(password=encoded, salt=gensalt())
    decoded = hashed.decode(encoding="utf-8")

    return decoded


def verify_password(plain_password: str, hashed_password: str) -> bool:
    plain_encoded = plain_password.encode(encoding="utf-8")
    hashed_encoded = hashed_password.encode(encoding="utf-8")

    return checkpw(password=plain_encoded, hashed_password=hashed_encoded)
