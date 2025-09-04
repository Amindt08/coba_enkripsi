from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization, hashes

# Generate pasangan kunci RSA
def generate_keys():
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048,
    )
    public_key = private_key.public_key()
    return private_key, public_key

# Simpan kunci ke file
def save_keys(private_key, public_key, priv_file="rsa_private.pem", pub_file="rsa_public.pem"):
    pem_private = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.TraditionalOpenSSL,
        encryption_algorithm=serialization.NoEncryption()
    )
    pem_public = public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    )
    with open(priv_file, "wb") as f:
        f.write(pem_private)
    with open(pub_file, "wb") as f:
        f.write(pem_public)

# Load private key
def load_private_key(filename="rsa_private.pem"):
    with open(filename, "rb") as f:
        return serialization.load_pem_private_key(f.read(), password=None)

# Load public key
def load_public_key(filename="rsa_public.pem"):
    with open(filename, "rb") as f:
        return serialization.load_pem_public_key(f.read())

# Enkripsi dengan public key
def encrypt(message, public_key):
    ciphertext = public_key.encrypt(
        message.encode(),
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    return ciphertext

# Dekripsi dengan private key
def decrypt(ciphertext, private_key):
    plaintext = private_key.decrypt(
        ciphertext,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    return plaintext.decode()
