from crypto_classic import (
    vigenere_encrypt,
    vigenere_decrypt
)

message = "Halo Rizki"

key = "GLOBAL"

encrypted = vigenere_encrypt(
    message,
    key
)

print(
    "Encrypted:",
    encrypted
)

decrypted = vigenere_decrypt(
    encrypted,
    key
)

print(
    "Decrypted:",
    decrypted
)