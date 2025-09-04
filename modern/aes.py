from cryptography.fernet import Fernet

# Generate key baru
def generate_key():
    return Fernet.generate_key()

# Simpan key ke file
def save_key(key, filename="aes.key"):
    with open(filename, "wb") as key_file:
        key_file.write(key)

# Load key dari file
def load_key(filename="aes.key"):
    with open(filename, "rb") as key_file:
        return key_file.read()

# Enkripsi plaintext
def encrypt(plaintext, key):
    cipher = Fernet(key)
    encrypted = cipher.encrypt(plaintext.encode())
    return encrypted

# Dekripsi ciphertext
def decrypt(ciphertext, key):
    cipher = Fernet(key)
    decrypted = cipher.decrypt(ciphertext).decode()
    return decrypted
