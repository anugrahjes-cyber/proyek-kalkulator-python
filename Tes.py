# Baca nilai akhir
nilai = float(input("Masukkan nilai mahasiswa (0-100): "))
# Tentukan grade dengan if-elif-else
if nilai >= 85:
    grade="A"
elif nilai >= 70:
    grade="B"
elif nilai >= 55:
    grade="C"
elif nilai >= 40:
    grade="D"
else:
    grade="E"
# Tampilkan nilai dan grade
print(grade)