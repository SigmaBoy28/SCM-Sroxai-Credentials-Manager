import base64
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

def pass_key(password: str) -> bytes:
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=b"SROXAI_ARISE_FIFTY_ONE",
        iterations=480000,
    )
    return base64.urlsafe_b64encode(kdf.derive(password.encode()))
