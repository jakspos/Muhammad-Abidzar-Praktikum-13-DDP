from menu import Menu

class Makanan(Menu):
    def __init__(self, nama, harga, stok, pedas):
        super().__init__(nama, harga, stok)
        self.pedas = pedas
        
soto = Makanan("Soto Betawi", 18000, 4, 1)
print(soto.pedas)
print(soto)

# Kesalahan: Tidak memiliki atribut nama, harga, dan _stok, karena __init__ di class Makanan menimpa __init__ milik Menu tanpa memanggil super().__init__(nama, harga, stok)
# Perbaikan: Menambahkan super().__init__(nama, harga, stok) di dalam __init__ class Makanan agar atribut induk dari Menu ikut dibuat dan print(soto) bisa berjalan