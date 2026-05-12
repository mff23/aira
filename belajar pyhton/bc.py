bengbeng = 2000
roti = 3000

print("Menu:")
print("1. Beng-beng =", bengbeng)
print("2. Roti =", roti)

pilih = input("Pilih menu : ")
jumlah = int(input("Jumlah: "))

total = 0

if pilih == "1":
    total = bengbeng * jumlah
elif pilih == "2":
    total = roti * jumlah
else:
    print("Pilihan tidak valid")


c = 500

if total > 0:
    hasil = total - c
    print("Total:", total)
    print("Diskon:", c)
    print("Hasil bayar:", hasil)