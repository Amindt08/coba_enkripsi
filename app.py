from flask import Flask, render_template, request
from classical import caesar, vigenere
from modern import aes, rsa
import os

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        text = request.form["text"]
        method = request.form["method"]
        action = request.form["action"]

        if method == "caesar":
            shift = int(request.form["shift"])
            if action == "encrypt":
                result = caesar.encrypt(text, shift)
            else:
                result = caesar.decrypt(text, shift)

        elif method == "vigenere":
            key = request.form["key"]
            if action == "encrypt":
                result = vigenere.encrypt(text, key)
            else:
                result = vigenere.decrypt(text, key)

        elif method == "aes":
            try:
                key = aes.load_key()
            except FileNotFoundError:
                key = aes.generate_key()
                aes.save_key(key)
            if action == "encrypt":
                result = aes.encrypt(text, key)
            else:
                result = aes.decrypt(text.encode(), key)

        elif method == "rsa":
            if not (os.path.exists("rsa_private.pem") and os.path.exists("rsa_public.pem")):
                private_key, public_key = rsa.generate_keys()
                rsa.save_keys(private_key, public_key)
            private_key = rsa.load_private_key()
            public_key = rsa.load_public_key()
            if action == "encrypt":
                encrypted = rsa.encrypt(text, public_key)
                result = encrypted.hex()
            else:
                encrypted_bytes = bytes.fromhex(text)
                result = rsa.decrypt(encrypted_bytes, private_key)

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
