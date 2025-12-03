from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os

from crypto_utils import load_student_private_key, decrypt_seed  # you already wrote these

app = FastAPI()

DATA_DIR = "/data"
SEED_PATH = os.path.join(DATA_DIR, "seed.txt")


class DecryptSeedRequest(BaseModel):
    encrypted_seed: str


@app.post("/decrypt-seed")
def decrypt_seed_endpoint(body: DecryptSeedRequest):
    try:
        # 1) load private key
        private_key = load_student_private_key("student_private.pem")

        # 2) decrypt to hex seed
        hex_seed = decrypt_seed(body.encrypted_seed, private_key)

        # 3) ensure /data exists
        os.makedirs(DATA_DIR, exist_ok=True)

        # 4) write seed to /data/seed.txt
        with open(SEED_PATH, "w") as f:
            f.write(hex_seed)

        return {"status": "ok"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Decryption failed: {e}")
@app.get("/generate-2fa")
def generate_2fa_endpoint():
    try:
        # 1) read hex_seed from /data/seed.txt
        with open(SEED_PATH, "r") as f:
            hex_seed = f.read().strip()

        # 2) generate TOTP code
        from totp_utils import generate_totp_code
        code = generate_totp_code(hex_seed)

        # 3) return code and validity (30 seconds)
        return {"code": code, "valid_for": 30}
    except FileNotFoundError:
        raise HTTPException(status_code=500, detail="Seed not decrypted yet")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating TOTP: {e}")
class Verify2FARequest(BaseModel):
    code: str


@app.post("/verify-2fa")
def verify_2fa_endpoint(body: Verify2FARequest):
    try:
        # 1) read hex_seed from /data/seed.txt
        with open(SEED_PATH, "r") as f:
            hex_seed = f.read().strip()

        # 2) verify TOTP code with ±1 period tolerance
        from totp_utils import verify_totp_code
        is_valid = verify_totp_code(hex_seed, body.code, valid_window=1)

        # 3) return result
        return {"valid": is_valid}
    except FileNotFoundError:
        raise HTTPException(status_code=500, detail="Seed not decrypted yet")
    except Exception as e:
        if "Missing code" in str(e):
            raise HTTPException(status_code=400, detail="Missing code")
        raise HTTPException(status_code=500, detail=f"Error verifying TOTP: {e}")

