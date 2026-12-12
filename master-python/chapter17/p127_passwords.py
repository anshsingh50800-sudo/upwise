import hashlib, hmac, secrets

def hash_password(password: str) -> str:
    salt = secrets.token_bytes(16)       # random per user
    key = hashlib.scrypt(password.encode(), salt=salt,
                         n=2**14, r=8, p=1)
    return salt.hex() + ":" + key.hex()

def verify(password: str, stored: str) -> bool:
    salt_hex, key_hex = stored.split(":")
    key = hashlib.scrypt(password.encode(),
                         salt=bytes.fromhex(salt_hex),
                         n=2**14, r=8, p=1)
    return hmac.compare_digest(key.hex(), key_hex)

stored = hash_password("S3cure!pass")
print(verify("S3cure!pass", stored), verify("x", stored))
print(len(secrets.token_urlsafe(32)), "char reset token")
