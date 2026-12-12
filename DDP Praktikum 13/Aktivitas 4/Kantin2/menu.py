"""Modul menu: class induk Menu (disediakan, tidak perlu diubah)."""

# Menciptakan fungsi rupiah untuk mengubah format angka menjadi teks mata uang Rupiah
def rupiah(angka):
    """Mengubah 15000 menjadi teks 'Rp15.000'"""
    # Mengembalikan teks Rp yang sudah diformat dengan pemisah titik setiap ribuan
    return "Rp" + f"{angka:,}".replace(",", ".")

# Menciptakan class induk bernama Menu
class Menu:

    # Menciptakan method untuk menyimpan nilai awal pada parameter yang dibuat
    def __init__(self, nama, harga, stok):
        # Menyimpan nilai parameter nama ke dalam atribut self.nama
        self.nama = nama
        # Menyimpan nilai parameter harga ke dalam atribut self.harga
        self.harga = harga
        # Menyimpan nilai parameter stok ke dalam atribut privat self._stok
        self._stok = stok
        # Membuat atribut self.terjual dengan nilai awal 0 untuk menghitung jumlah terjual
        self.terjual = 0

    # Menciptakan method untuk mengecek dan mengambil sisa stok menu
    def sisa_stok(self):
        # Mengembalikan nilai sisa stok saat ini
        return self._stok

    # Menciptakan method untuk mengurangi stok saat ada pembelian sejumlah tertentu
    def kurangi_stok(self, jumlah):
        # Mengecek apakah jumlah pembelian lebih dari 0 dan tidak melebihi sisa stok
        if 0 < jumlah <= self._stok:
            # Mengurangi sisa stok sejumlah yang dibeli
            self._stok -= jumlah
            # Menambahkan jumlah terjual sesuai jumlah pembelian
            self.terjual += jumlah
            # Mengembalikan nilai True jika stok berhasil dikurangi
            return True
        # Mengembalikan nilai False jika stok tidak mencukupi atau jumlah tidak valid
        return False

    # Menciptakan method untuk menentukan harga jual dasar dari Menu
    def harga_jual(self):
        # Mengembalikan nilai atribut self.harga
        return self.harga

    # Menciptakan method untuk menentukan jenis default dari class induk Menu
    def jenis(self):
        # Mengembalikan teks Menu
        return "Menu"

    # Menciptakan method __str__ untuk mengatur format tampilan teks saat objek dicetak
    def __str__(self):
        # Mengembalikan teks berisi jenis, nama menu, harga jual dalam format rupiah, dan sisa stok
        return (f"{self.jenis():<8} {self.nama:<12}"
                f"{rupiah(self.harga_jual()):>9} (stok {self._stok})")