import base64
import pyotp  # make sure: pip3 install pyotp


def generate_totp_code(hex_seed: str) -> str:
    if len(hex_seed) != 64:
        raise ValueError(f"Seed length is {len(hex_seed)}, expected 64")

    seed_bytes = bytes.fromhex(hex_seed)
    base32_seed = base64.b32encode(seed_bytes).decode("utf-8")
    totp = pyotp.TOTP(base32_seed)  # SHA1, 30s, 6 digits by default
    return totp.now()


def verify_totp_code(hex_seed: str, code: str, valid_window: int = 1) -> bool:
    seed_bytes = bytes.fromhex(hex_seed)
    base32_seed = base64.b32encode(seed_bytes).decode("utf-8")
    totp = pyotp.TOTP(base32_seed)
    return totp.verify(code, valid_window=valid_window)
