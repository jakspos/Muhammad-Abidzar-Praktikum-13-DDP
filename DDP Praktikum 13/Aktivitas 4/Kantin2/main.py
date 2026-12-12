"""Kantin Digital 2.0 - program utama Praktikum 13."""
# Mengimport modul random untuk mengacak angka dan pilihan menu
import random
# Mengimport fungsi rupiah dari modul menu
from menu import rupiah
# Mengimport class anak Makanan, Minuman, dan MenuPromo dari modul jenis_menu
from jenis_menu import Makanan, Minuman, MenuPromo

# Menyimpan data NIM dan nama panggilan pribadi
NIM = "0110226126"
NAMA_PANGGILAN = "Bijar"

# Mengambil digit terakhir NIM untuk nilai A (jika 0 diganti menjadi 10)
A = int(NIM[-1]) if NIM[-1] != "0" else 10
# Mengambil dua digit terakhir NIM untuk nilai B (jika kurang dari 10 ditambah 10)
B = int(NIM[-2:]) if int(NIM[-2:]) >= 10 else int(NIM[-2:]) + 10
# Mengubah NIM menjadi bilangan bulat untuk dijadikan seed pengacakan
SEED = int(NIM)

# Menciptakan fungsi siapkan untuk membuat daftar menu dengan stok acak 3-8
def siapkan(seed):
    """Daftar menu dengan stok acak 3-8."""
    # Mengatur titik awal pengacakan berdasarkan seed agar hasilnya konsisten
    random.seed(seed)
    # Mengembalikan list berisi objek Makanan, Minuman, dan MenuPromo
    return [
        Makanan("Nasi Goreng", 15000, random.randint(3, 8), 2),
        Makanan("Mie Ayam", 13000, random.randint(3, 8), 1),
        Makanan("Gado-gado", 12000, random.randint(3, 8), 0),
        Minuman("Es Teh", 3000, random.randint(3, 8), True),
        Minuman("Teh Hangat", 3000, random.randint(3, 8), False),
        Minuman("Jus Alpukat", 8000, random.randint(3, 8), True),
        # Menambahkan objek MenuPromo sebagai menu bonus dengan diskon 20%
        MenuPromo("Paket Ayam Geprek", 20000, random.randint(3, 8), 20),
    ]

# Menciptakan fungsi jualan untuk mensimulasikan transaksi acak sebanyak kali
def jualan(daftar, kali):
    """Sejumlah transaksi acak: satu menu, 1-3 porsi."""
    # Membuat variabel awal untuk menghitung total pendapatan dan transaksi yang ditolak
    pendapatan = 0
    ditolak = 0
    # Melakukan perulangan transaksi sebanyak nilai parameter kali
    for _ in range(kali):
        # Memilih satu menu secara acak dari daftar
        menu = random.choice(daftar)
        # Menentukan jumlah porsi yang dibeli secara acak antara 1 sampai 3
        jumlah = random.randint(1, 3)
        # Mengecek apakah stok menu mencukupi untuk dikurangi sejumlah pembelian
        if menu.kurangi_stok(jumlah):
            # Menambahkan hasil perkalian harga jual dan jumlah porsi ke pendapatan
            pendapatan += menu.harga_jual() * jumlah
        else:
            # Menambahkan hitungan transaksi ditolak jika stok tidak mencukupi
            ditolak += 1
    # Mengembalikan total pendapatan dan jumlah transaksi yang ditolak setelah semua perulangan selesai
    return pendapatan, ditolak

# Menciptakan fungsi utama main untuk menjalankan alur program Kantin Digital 2.0
def main():
    # Memanggil fungsi siapkan untuk membuat daftar menu awal
    daftar = siapkan(SEED)
    # Mencetak judul dan daftar seluruh menu hari ini
    print("=== MENU HARI INI ===")
    for menu in daftar:
        print(menu)

    # Menjalankan simulasi penjualan sebanyak 10 + A kali dan menyimpan hasilnya
    pendapatan, ditolak = jualan(daftar, 10 + A)

    # Membuat variabel awal untuk menghitung total porsi makanan, minuman, dan promo yang terjual
    porsi_makanan = 0
    porsi_minuman = 0
    porsi_promo = 0
    # Melakukan perulangan untuk mengecek jenis setiap menu menggunakan isinstance
    for menu in daftar:
        # Mengecek jika objek menu merupakan turunan dari class Makanan
        if isinstance(menu, Makanan):
            # Menambahkan jumlah terjual ke total porsi makanan
            porsi_makanan += menu.terjual
        # Mengecek jika objek menu merupakan turunan dari class Minuman
        elif isinstance(menu, Minuman):
            # Menambahkan jumlah terjual ke total porsi minuman
            porsi_minuman += menu.terjual
        # Mengecek jika objek menu merupakan turunan dari class MenuPromo
        elif isinstance(menu, MenuPromo):
            # Menambahkan jumlah terjual ke total porsi promo
            porsi_promo += menu.terjual

    # Mencetak laporan hasil penjualan untuk NAMA_PANGGILAN
    print("\n=== LAPORAN UNTUK", NAMA_PANGGILAN, "===")
    print("Transaksi     :", 10 + A, "(ditolak", ditolak, ")")
    print("Pendapatan    :", rupiah(pendapatan))
    print("Porsi makanan :", porsi_makanan)
    print("Porsi minuman :", porsi_minuman)
    print("Porsi promo   :", porsi_promo)

    # Mencetak judul dan daftar sisa stok setiap menu setelah penjualan
    print("\n=== SISA STOK ===")
    for menu in daftar:
        print(menu)

# Mengecek apakah file ini dijalankan langsung sebagai program utama
if __name__ == "__main__":
    # Memanggil fungsi main untuk memulai program
    main()