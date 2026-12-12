from menu import Menu

class Makanan(Menu):
    def __init__(self, nama, harga, stok, pedas):
        super().__init__(nama, harga, stok)
        self.pedas = pedas

    def __str__(self):
        return super().__str__() + " pedas " + str(self.pedas)

nasi = Makanan("Nasi Goreng", 15000, 3, 2)
print(nasi)

# Kesalahan: Pada method def __str__(self):, bagian returnnya menggunakan str(self) menyebabkan methodnya memanggil dirinya sendiri terus menerus
# Perbaikan: Mengganti str(self) menjadi super().__str__() agar memanggil method __str__ milik class induk Menu