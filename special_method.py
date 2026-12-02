
class Mahasiswa:

    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    # Menampilkan informasi mahasiswa
    def __str__(self):
        return f"Nama: {self.nama}, Nilai: {self.nilai}"

    # Membandingkan nilai
    def __gt__(self, other):
        return self.nilai > other.nilai

    # Menjumlahkan nilai
    def __add__(self, other):
        return self.nilai + other.nilai

    # Mengalikan nilai
    def __mul__(self, faktor):
        return self.nilai * faktor


# Membuat objek
a = Mahasiswa("Budi", 80)
b = Mahasiswa("Ahmad", 90)

print(a)
print(b)

if b > a:
    print(f"{b.nama} memiliki nilai lebih tinggi")

print("Total nilai:", a + b)
print("Nilai Ahmad x 2:", b * 2)
