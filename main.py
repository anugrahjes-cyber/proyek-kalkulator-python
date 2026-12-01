from tambah_kurang import tambah, kurang
from kali_bagi import kali, bagi
from pangkat_modulus import pangkat, modulus

while True:
    print("\n=== KALKULATOR SEDERHANA ===")
    print("1. Tambah (+)")
    print("2. Kurang (-)")
    print("3. Kali (x)")
    print("4. Bagi (:)")
    print("5. Pangkat (^)")
    print("6. Sisa Bagi / Modulus (%)")
    print("0. Keluar")

    pilihan = input("Pilih operasi (0-6): ")

    if pilihan == "0":
        print("Program selesai. Terima kasih!")
        break

    if pilihan in ["1", "2", "3", "4", "5", "6"]:
        angka1 = float(input("Masukkan angka pertama: "))
        angka2 = float(input("Masukkan angka kedua: "))

        if pilihan == "1":
            print("Hasil:", tambah(angka1, angka2))
        elif pilihan == "2":
            print("Hasil:", kurang(angka1, angka2))
        elif pilihan == "3":
            print("Hasil:", kali(angka1, angka2))
        elif pilihan == "4":
            print("Hasil:", bagi(angka1, angka2))
        elif pilihan == "5":
            print("Hasil:", pangkat(angka1, angka2))
        elif pilihan == "6":
            print("Hasil:", modulus(angka1, angka2))
    else:
        print("Pilihan tidak tersedia, silakan coba lagi.")
