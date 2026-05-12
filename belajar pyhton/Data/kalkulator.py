a = int (input("angka 1 :"))
b = int (input("angka 2 :"))

print("1. Tambah")
print("2. Kurang")
print("3. Kali")
print("4. Bagi")

pilih = input("Pilih:")

if pilih == "1":
    print("Hasil:", a+b)
elif pilih == "2":
    print("Hasil:", a-b)
elif pilih == "3":
    print("Hasil:", a*b)
elif pilih == "4":
    print("Hasil:", a/b)
else: 
    print("Pilihan tidak valid")