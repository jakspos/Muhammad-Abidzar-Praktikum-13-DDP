from menu import Menu

class Minuman(Menu):
    def __init__(self, nama, harga, stok, dingin):
        self.nama = nama
        self.harga = harga
        self._stok = stok
        self.dingin = dingin

es = Minuman("Es Teh", 3000, 5, True)
print(es.nama, es.harga)
print(es.harga_jual())

# Kesalahan: Pada class Minuman belum mewarisi atribut induk atau atribut Menu dari menu.py
# Perbaikan: Pada class Minuman ditambahkan atribut induk(Menu) agar print(es.harga_jual()) dapat membaca method harga_jual() dari class Menu