# --- Program Kasir Interaktif ---

def hitung_harga_akhir(total_belanja, adalah_member):
    """
    Menghitung harga akhir setelah diskon dan pajak 11%.
    """
    diskon = 0

    if adalah_member:
        if total_belanja > 500000:
            diskon = 0.15
        elif total_belanja >= 100000:
            diskon = 0.10
        else:
            diskon = 0.05
    else:
        if total_belanja > 500000:
            diskon = 0.05
        else:
            diskon = 0.0

    harga_akhir = total_belanja * (1 - diskon)
    harga_total = harga_akhir + (harga_akhir * 0.11)
    
    return harga_total


# --- Bagian Input dan Output ---
print("--- Selamat Datang di Kasir ---")

# Meminta input dari pengguna
try:
    input_belanja = float(input("Masukkan total belanja (Rp): "))
    input_member = input("Apakah member? (y/n): ").strip().lower()

    # Mengubah input 'y/n' menjadi tipe data boolean (True/False)
    if input_member == 'y':
        status_member = True
        teks_member = "Ya (Member)"
    else:
        status_member = False
        teks_member = "Tidak (Non-Member)"

    # Memproses perhitungan
    hasil_akhir = hitung_harga_akhir(input_belanja, status_member)

    # Menampilkan output
    print("\n--- Rincian Pembayaran ---")
    print(f"Total Belanja : Rp {input_belanja:,.2f}")
    print(f"Status Member : {teks_member}")
    print(f"Harga Total   : Rp {hasil_akhir:,.2f} (Sudah termasuk diskon & pajak 11%)")

except ValueError:
    print("Kesalahan: Harap masukkan angka yang valid untuk total belanja!")