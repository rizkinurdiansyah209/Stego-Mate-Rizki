from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives.asymmetric import padding

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives import serialization


# ==========================
# Generate RSA Keys
# ==========================

def generate_keys():

    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048
    )

    public_key = private_key.public_key()

    private_pem = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption()
    )

    public_pem = public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    )

    return (
        public_pem.decode(),
        private_pem.decode()
    )


# ==========================
# Encrypt RSA
# ==========================

def rsa_encrypt(
    message,
    public_key_pem
):

    public_key = serialization.load_pem_public_key(
        public_key_pem.encode()
    )

    encrypted = public_key.encrypt(
        message.encode(),
        padding.OAEP(
            mgf=padding.MGF1(
                algorithm=hashes.SHA256()
            ),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    return encrypted.hex()


# ==========================
# Decrypt RSA
# ==========================

def rsa_decrypt(
    ciphertext_hex,
    private_key_pem
):

    private_key = serialization.load_pem_private_key(
        private_key_pem.encode(),
        password=None
    )

    ciphertext = bytes.fromhex(
        ciphertext_hex
    )

    decrypted = private_key.decrypt(
        ciphertext,
        padding.OAEP(
            mgf=padding.MGF1(
                algorithm=hashes.SHA256()
            ),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    return decrypted.decode()

# ==========================
# Digital Signature
# ==========================

def sign_message(
    message,
    private_key_pem
):

    private_key = serialization.load_pem_private_key(
        private_key_pem.encode(),
        password=None
    )

    signature = private_key.sign(
        message.encode(),
        padding.PSS(
            mgf=padding.MGF1(
                hashes.SHA256()
            ),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )

    return signature.hex()


# ==========================
# Verify Signature
# ==========================

def verify_signature(
    message,
    signature_hex,
    public_key_pem
):

    try:

        public_key = serialization.load_pem_public_key(
            public_key_pem.encode()
        )

        public_key.verify(
            bytes.fromhex(signature_hex),
            message.encode(),
            padding.PSS(
                mgf=padding.MGF1(
                    hashes.SHA256()
                ),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )

        return True

    except:

        return False