from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import padding
import base64


def load_student_private_key(path: str = "student_private.pem"):
    with open(path, "rb") as f:
        key_data = f.read()
    private_key = serialization.load_pem_private_key(
        key_data,
        password=None,
    )
    return private_key


def decrypt_seed(encrypted_seed_b64: str, private_key) -> str:
    ciphertext = base64.b64decode(encrypted_seed_b64)
    plaintext_bytes = private_key.decrypt(
        ciphertext,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None,
        ),
    )
    hex_seed = plaintext_bytes.decode("utf-8")
    if len(hex_seed) != 64:
        raise ValueError(f"Decrypted seed length is {len(hex_seed)}, expected 64")
    allowed = set("0123456789abcdef")
    if any(c not in allowed for c in hex_seed):
        raise ValueError("Decrypted seed is not valid lowercase hex")
    return hex_seed
