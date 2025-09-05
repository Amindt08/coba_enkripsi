# from classic import caesar, vigenere
# from modern import aes, rsa
# import os

# def main():
#     print("=== Aplikasi Enkripsi ===")
#     print("1. Caesar Cipher")
#     print("2. Vigenere Cipher")
#     print("3. AES (Advanced Encryption Standard)")
#     print("4. RSA (Rivest–Shamir–Adleman)")
#     print("5. Keluar")

#     choice = input("Pilih metode: ")

#     if choice == "1":
#         text = input("Masukkan teks: ")
#         shift = int(input("Masukkan shift: "))
#         encrypted = caesar.encrypt(text, shift)
#         print("Hasil Enkripsi:", encrypted)
#         print("Hasil Dekripsi:", caesar.decrypt(encrypted, shift))

#     elif choice == "2":
#         text = input("Masukkan teks: ")
#         key = input("Masukkan key: ")
#         encrypted = vigenere.encrypt(text, key)
#         print("Hasil Enkripsi:", encrypted)
#         print("Hasil Dekripsi:", vigenere.decrypt(encrypted, key))

#     elif choice == "3":
#         try:
#             key = aes.load_key()
#         except FileNotFoundError:
#             key = aes.generate_key()
#             aes.save_key(key)

#         text = input("Masukkan teks: ")
#         encrypted = aes.encrypt(text, key)
#         print("Hasil Enkripsi:", encrypted)
#         print("Hasil Dekripsi:", aes.decrypt(encrypted, key))

#     elif choice == "4":
#         # Generate key jika belum ada
#         if not (os.path.exists("rsa_private.pem") and os.path.exists("rsa_public.pem")):
#             private_key, public_key = rsa.generate_keys()
#             rsa.save_keys(private_key, public_key)
#             print("Kunci RSA berhasil dibuat!")
#         else:
#             private_key = rsa.load_private_key()
#             public_key = rsa.load_public_key()

#         text = input("Masukkan teks: ")
#         encrypted = rsa.encrypt(text, public_key)
#         print("Hasil Enkripsi:", encrypted)

#         decrypted = rsa.decrypt(encrypted, private_key)
#         print("Hasil Dekripsi:", decrypted)

# if __name__ == "__main__":
#     main()
