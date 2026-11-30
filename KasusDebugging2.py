# --- Studi Kasus Debugging 2 ---
# Fokus: Bug Logika, Step Into, Watch, Call Stack
def hitung_harga_akhir(total_belanja, adalah_member):
    """
    Menghitung harga akhir setelah diskon.

    Aturan Diskon:
    1. Member:
       - Belanja > 500.000: Diskon 15%
       - Belanja 100.000 s/d 500.000: Diskon 10%
       - Belanja < 100.000: Diskon 5%
    2. Non-Member:
       - Belanja > 500.000: Diskon 5%
       - Belanja <= 500.000: Diskon 0%
    """
    diskon = 0  # <--- Letakkan breakpoint di baris ini

    if adalah_member:
        if total_belanja > 500000:
            diskon = 0.15
        elif total_belanja >= 100000:
            diskon = 0.10
        else:
            diskon = 0.05
    else:
        # Logika non-member
        if total_belanja > 500000:
            diskon = 0.05
        else:
            diskon = 0.0

    harga_akhir = total_belanja * (1 - diskon)

    # Tambahan: Pajak 11% ditambahkan SETELAH diskon
    harga_total = harga_akhir + (harga_akhir * 0.11)

    return harga_total


# --- SKENARIO PENGUJIAN ---
# Gunakan debugger (F5) untuk menjalankan ini.
# Letakkan breakpoint di baris 'diskon = 0' di dalam fungsi.

print("--- Selamat Datang di Kasir ---")

# Skenario 1: Member, belanja 600.000 (Harusnya dapat 15%)
harga_1 = hitung_harga_akhir(600000, True)
print(f"Kasus 1 (Member, 600k) | Harusnya: Rp 566.100,00 | Aktual: Rp {harga_1:,.2f}")

# Skenario 2: Member, belanja 200.000 (Harusnya dapat 10%)
harga_2 = hitung_harga_akhir(200000, True)
print(f"Kasus 2 (Member, 200k) | Harusnya: Rp 199.800,00 | Aktual: Rp {harga_2:,.2f}")

# Skenario 3: Member, belanja 50.000 (Harusnya dapat 5%)
harga_3 = hitung_harga_akhir(50000, True)
print(f"Kasus 3 (Member, 50k)  | Harusnya: Rp 52.725,00  | Aktual: Rp {harga_3:,.2f}")

# Skenario 4: Non-Member, belanja 600.000 (Harusnya dapat 5%)
harga_4 = hitung_harga_akhir(600000, False)
print(f"Kasus 4 (Non-Member, 600k) | Harusnya: Rp 632.700,00 | Aktual: Rp {harga_4:,.2f}")

# Skenario 5: Non-Member, belanja 100.000 (Harusnya dapat 0%)
harga_5 = hitung_harga_akhir(100000, False)
print(f"Kasus 5 (Non-Member, 100k) | Harusnya: Rp 111.000,00 | Aktual: Rp {harga_5:,.2f}")