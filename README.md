# Kalkulator Multi-Fungsi 

## Pendahuluan
Perangkat lunak berbasis konsol ini dirancang menggunakan bahasa pemrograman Python untuk mempermudah perhitungan matematika dasar hingga operasi lanjutan seperti perpangkatan dan modulus. Prograum ini dibuat guna memenuhi tugas kelompok secara kolaboratif menggunakan kontrol versi Git dan GitHub agar menjadi dokumentasi yang profesional dan informatif.

## Fitur Utama
* **Operasi Aritmatika Dasar:** Penjumlahan dan pengurangan (`tambah_kurang.py`), serta perkalian dan pembagian (`kali_bagi.py`).
* **Operasi Lanjutan:** Perpangkatan dan modulus (`pangkat_modulus.py`).
* **Antarmuka Konsol (`main.py`):** Menjalankan program kalkulator secara interaktif melalui terminal/konsol.
* **Pengembangan Kolaboratif:** Dikelola menggunakan Git dan GitHub untuk memudahkan kontribusi tim.

  ## Panduan Instalasi
1. Pastikan **Python 3** sudah terinstal di komputer Anda (cek dengan perintah `python --version`).
2. Unduh (*clone*) repositori ini ke komputer lokal melalui terminal:
   ```bash
   git clone [https://github.com/anugrahjes-cyber/proyek-kalkulator-python.git](https://github.com/anugrahjes-cyber/proyek-kalkulator-python.git)

  ## Panduan Menjalankan
1. **Buka Terminal / Command Prompt** dan pastikan direktori aktif sudah berada di dalam folder proyek (`proyek-kalkulator-python`).
2. **Jalankan file utama** menggunakan perintah berikut:
   ```bash
   python main.py
3. Ikuti instruksi interaktif yang muncul di layar untuk melakukan perhitungan.

## Dokumentasi Teknis
### Diagram Flowchart Sistem
```mermaid
flowchart TD
    A([Mulai]) --> B[/Tampilkan Menu Utama:<br/>1. Tambah | 2. Kurang | 3. Kali<br/>4. Bagi | 5. Pangkat | 6. Modulus | 0. Keluar/]
    B --> C[/Input Pilihan Menu/]
    C --> D{Pilihan == 0?}
    D -- Ya --> E([Selesai / Keluar Program])
    D -- Tidak --> F{Pilihan Valid 1 - 6?}
    F -- Tidak --> G[/Tampilkan Pesan:<br/>Pilihan tidak valid!/] --> B
    F -- Ya --> H[/Input Bilangan Pertama & Bilangan Kedua/]
    H --> I{Percabangan Jenis Operasi}
    I -- "1 atau 2" --> J[Panggil Fungsi dari tambah_kurang.py]
    I -- "3 atau 4" --> K[Panggil Fungsi dari kali_bagi.py<br/>Cek Validasi Pembagi != 0]
    I -- "5 atau 6" --> L[Panggil Fungsi dari pangkat_modulus.py]
    J --> M[/Tampilkan Hasil Perhitungan/]
    K --> M
    L --> M
    M --> B
```

### Penjelasan Alur Sistem (Flowchart)
1. **Mulai & Tampilan Menu Utama:**
   Saat file `main.py` dijalankan, program memasuki perulangan (`while True`) dan mencetak daftar menu operasi kalkulator beserta opsi keluar (`0`) di layar terminal.
2. **Input Pilihan & Kondisi Keluar (`Pilihan == 0?`):**
   Sistem membaca input pilihan menu dari pengguna. Jika pengguna memasukkan angka `0`, alur program langsung mengarah ke terminator **Selesai** dan menghentikan program.
3. **Validasi Nomor Menu (`Pilihan Valid 1 - 6?`):**
   Jika input pengguna berada di luar angka `1` sampai `6`, program menampilkan pesan kesalahan (*"Pilihan tidak valid!"*) dan mengembalikan alur ke tampilan menu utama tanpa menghentikan aplikasi.
4. **Input Bilangan & Pemanggilan Modul Fungsi:**
   Jika pilihan menu valid, pengguna diminta memasukkan dua buah bilangan (`float`). Selanjutnya, program meneruskan nilai tersebut ke modul terkait:
   * **Pilihan 1 & 2:** Memanggil fungsi penjumlahan dan pengurangan pada `tambah_kurang.py`.
   * **Pilihan 3 & 4:** Memanggil fungsi perkalian dan pembagian pada `kali_bagi.py` (dilengkapi validasi untuk mencegah pembagian dengan angka `0`).
   * **Pilihan 5 & 6:** Memanggil fungsi perpangkatan dan modulus pada `pangkat_modulus.py`.
5. **Menampilkan Hasil & Iterasi Berulang:**
   Hasil perhitungan dari masing-masing modul dikembalikan ke `main.py` untuk dicetak ke layar, lalu garis alur kembali ke tampilan menu utama agar pengguna dapat melakukan perhitungan berikutnya.


## Daftar Kontributor

| No | Nama Lengkap | NIM | Akun GitHub | Peran & Kontribusi |
| :--- | :--- | :--- | :--- | :--- |
| 1 | *[Anugrah Jeskal Selah]* | *[260211060004]* | [@anugrahjes-cyber](https://github.com/anugrahjes-cyber) | Pengembangan modul `main.py` & repository owner |
| 2 | *Marvel Edward Lapian* | *260211060077* | [@marvellapian](https://github.com/marvellapian) | Pengembangan modul `pangkat_modulus.py` & collabolator |
| 3 | *[Izak Barnabas Hormati]* | *[260211060097]* | [@izakhormati07-png](https://github.com/izakhormati07-png) | Pengembangan modul `tambah_kurang.py` & collabolator |
| 4 | *[Marcello Adriano Manoppo]* | *[260211060113]* | [@marchellomanoppo12-oss
](https://github.com/marchellomanoppo12-oss) | Penyusunan dokumentasi `kali_bagi.py`, & collabolator |
