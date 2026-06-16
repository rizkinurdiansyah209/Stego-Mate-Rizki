from crypto_rsa import *

public_key, private_key = generate_keys()

message = "Halo Rizki"

encrypted = rsa_encrypt(
    message,
    public_key
)

print(
    "Cipher:",
    encrypted[:100]
)

decrypted = rsa_decrypt(
    encrypted,
    private_key
)

print(
    "Plain:",
    decrypted
)