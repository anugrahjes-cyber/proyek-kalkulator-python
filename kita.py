angka=int(input("Masukkan angka:"))
if angka%2==0:
    print("Angka Genap")
else:
    print ("Angka Ganjil")


N = int(input("Masukkan nilai N: "))
sum = 0
for i in range(1, N + 1):
    sum += i
print(sum)