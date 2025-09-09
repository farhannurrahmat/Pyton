import math

r = int (input("Masukkan jari-jari lingkaran : "))   
r2 = math.pow(r,2)
luas_lingkaran = math.pi * r2
print(f'Luas lingkaran adalah {luas_lingkaran:.2f}')
type(luas_lingkaran)
print()

d = int (input("Masukkan diameter lingkaran : "))
keliling_lingkaran = math.pi * d
print("Keliling lingkaran adalah", keliling_lingkaran)
print()

a = int (input("Masukkan alas segitiga: "))
t = int (input("Masukkan tinggi segitiga: "))
luas_segitiga = 0.5 * a * t
print("Luas segitiga adalah", luas_segitiga)
print()

jam_pertama = 5000
jam_selanjutnya = 3000
jam = int (input("Masukkan jumlah jam: "))
if (jam <= 1):
     biaya = jam_pertama * jam
else:   
    biaya = jam_pertama + (jam - 1) * jam_selanjutnya
print("Total biaya parkir adalah Rp", biaya)
print()

harga_tiket_dewasa = 50000
harga_tiket_anak = 30000
tiket_dewasa = int (input("Masukkan jumlah tiket dewasa: "))
tiket_anak = int (input("Masukkan jumlah tiket anak-anak: "))
total_harga_awal = (harga_tiket_dewasa * tiket_dewasa) + (harga_tiket_anak * tiket_anak)
total_pajak = total_harga_awal * 5/100
total_harga = total_harga_awal + total_pajak
print("Total harga tiket adalah Rp", total_harga)



