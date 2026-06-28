import base64
import sys
from pathlib import Path

import requests
from dotenv import load_dotenv

# Load variables from .env (which is gitignored) into the environment.
load_dotenv()
import os

REVE_API_KEY = os.getenv("REVE_API_KEY")
if not REVE_API_KEY:
    sys.exit(
        "Error: REVE_API_KEY not found. Copy .env.example to .env and add your key."
    )

API_URL = "https://api.reve.com/v2/image/create"
OUTPUT_PATH = Path("mountain.png")

headers = {
    "Authorization": f"Bearer {REVE_API_KEY}",
    "Accept": "application/json",
    "Content-Type": "application/json",
}

payload = {"instruction": "A beautiful sunset over mountains"}

try:
    response = requests.post(API_URL, headers=headers, json=payload, timeout=120)
except requests.RequestException as exc:
    sys.exit(f"Network error: {exc}")

print(f"Status: {response.status_code}")
print(f"Request ID: {response.headers.get('X-Reve-Request-Id', 'n/a')}")
print(f"Credits used: {response.headers.get('X-Reve-Credits-Used', 'n/a')}")
print(f"Credits remaining: {response.headers.get('X-Reve-Credits-Remaining', 'n/a')}")

if not response.ok:
    # Show the error code and body so you can see exactly what went wrong.
    error_code = response.headers.get("X-Reve-Error-Code")
    if error_code:
        print(f"Error code: {error_code}")
    print(f"Response body: {response.text}")
    sys.exit(1)

# application/json response: {"image": "<base64>", ...}
data = response.json()
image_b64 = data.get("image")
if not image_b64:
    sys.exit(f"No image in response. Full body: {data}")

OUTPUT_PATH.write_bytes(base64.b64decode(image_b64))
print(f"Saved image to {OUTPUT_PATH.resolve()}")