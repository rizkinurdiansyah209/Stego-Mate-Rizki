from crypto_rsa import *

public_key, private_key = generate_keys()

message = "Halo Rizki"

signature = sign_message(
    message,
    private_key
)

print("Signature:")
print(signature)

result = verify_signature(
    message,
    signature,
    public_key
)

print("Valid:", result)