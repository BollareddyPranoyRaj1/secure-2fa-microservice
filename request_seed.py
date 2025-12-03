import requests

API_URL = "https://eajeyq4r3zljoq4rpovy2nthda0vtjqf.lambda-url.ap-south-1.on.aws/"

def request_seed(student_id: str, github_repo_url: str, api_url: str = API_URL):
    # Step 1: Read student public key from PEM file
    with open("student_public.pem", "r") as f:
        public_key_pem = f.read()

    # Step 2: Prepare HTTP POST request payload
    payload = {
        "student_id": student_id,
        "github_repo_url": github_repo_url,
        "public_key": public_key_pem,
    }

    # Step 3: Send POST request to instructor API
    response = requests.post(api_url, json=payload, timeout=15)
    response.raise_for_status()

    # Step 4: Parse JSON response
    data = response.json()
    if data.get("status") != "success":
        raise RuntimeError(f"API error: {data}")

    encrypted_seed = data["encrypted_seed"]

    # Step 5: Save encrypted seed to file
    with open("encrypted_seed.txt", "w") as f:
        f.write(encrypted_seed)

    print("encrypted_seed.txt saved successfully")

if __name__ == "__main__":
    # put your real values here
    STUDENT_ID = "23P31A0508"
    REPO_URL = "https://github.com/BollareddyPranoyRaj1/secure-2fa-microservice"
    request_seed(STUDENT_ID, REPO_URL)
