def decrypt_seed(encrypted_seed_b64: str, private_key) -> str:
    """
    Decrypt base64-encoded encrypted seed using RSA/OAEP

    Args:
        encrypted_seed_b64: Base64-encoded ciphertext
        private_key: RSA private key object

    Returns:
        Decrypted hex seed (64-character string)
    """
    import base64
    from cryptography.hazmat.primitives.asymmetric import padding
    from cryptography.hazmat.primitives import hashes

    # 1. Base64 decode the encrypted seed string
    ciphertext = base64.b64decode(encrypted_seed_b64)

    # 2. RSA/OAEP decrypt with SHA-256
    plaintext_bytes = private_key.decrypt(
        ciphertext,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None,
        ),
    )

    # 3. Decode bytes to UTF-8 string
    hex_seed = plaintext_bytes.decode("utf-8")

    # 4. Validate: must be 64-character hex string
    if len(hex_seed) != 64:
        raise ValueError(f"Decrypted seed length is {len(hex_seed)}, expected 64")

    allowed = set("0123456789abcdef")
    if any(c not in allowed for c in hex_seed):
        raise ValueError("Decrypted seed is not valid lowercase hex")

    # 5. Return hex seed
    return hex_seed
