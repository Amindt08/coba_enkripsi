def generate_key(text, key):
    """Perpanjang key agar sama panjang dengan teks"""
    key = list(key)
    if len(text) == len(key):
        return "".join(key)
    else:
        for i in range(len(text) - len(key)):
            key.append(key[i % len(key)])
    return "".join(key)

def encrypt(text, key):
    key = generate_key(text, key)
    cipher_text = ""
    for i in range(len(text)):
        if text[i].isalpha():
            base = 'A' if text[i].isupper() else 'a'
            cipher_text += chr((ord(text[i]) + ord(key[i].upper()) - 2*ord('A')) % 26 + ord(base))
        else:
            cipher_text += text[i]
    return cipher_text

def decrypt(cipher_text, key):
    key = generate_key(cipher_text, key)
    orig_text = ""
    for i in range(len(cipher_text)):
        if cipher_text[i].isalpha():
            base = 'A' if cipher_text[i].isupper() else 'a'
            orig_text += chr((ord(cipher_text[i]) - ord(key[i].upper()) + 26) % 26 + ord(base))
        else:
            orig_text += cipher_text[i]
    return orig_text
