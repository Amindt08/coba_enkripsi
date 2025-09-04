# 🔐 Aplikasi Enkripsi (Kriptografi dan Keamanan Informasi)

Proyek ini dibuat untuk memenuhi tugas mata kuliah **Kriptografi dan Keamanan Informasi**.  
Aplikasi ini memungkinkan pengguna melakukan **enkripsi** dan **dekripsi** teks menggunakan **4 metode enkripsi**:  

- **Caesar Cipher** (Klasik)  
- **Vigenère Cipher** (Klasik)  
- **AES (Advanced Encryption Standard)** (Modern, Simetris)  
- **RSA (Rivest–Shamir–Adleman)** (Modern, Asimetris)  

---

## 📂 Struktur Folder
```bash
enkripsi-app/
│── classical/
│ ├── caesar.py
│ └── vigenere.py
│── modern/
│ ├── aes.py
│ └── rsa.py
│── main.py
│── requirements.txt
│── README.md
```

---

## ⚙️ Instalasi
Pastikan Python 3.8+ sudah terinstall.  
Lalu install dependensi:

```bash
pip install cryptography
```

---

## ▶️ Cara Menjalankan 

```bash
python main.py
```

---

## 📖 Contoh Penggunaan

1. Caesar Cipher
```bash
Masukkan teks: HELLO
Masukkan shift: 3
Hasil Enkripsi: KHOOR
Hasil Dekripsi: HELLO
```
2. Vigenère Cipher
```bash
Masukkan teks: HELLO
Masukkan key: KEY
Hasil Enkripsi: RIJVS
Hasil Dekripsi: HELLO
```
3. AES
```bash
Masukkan teks: HELLO
Hasil Enkripsi: gAAAAAB...
Hasil Dekripsi: HELLO
```
4. RSA
```bash
Masukkan teks: HELLO WORLD
Hasil Enkripsi: b'\x92\xaf...\x88'
Hasil Dekripsi: HELLO WORLD
```