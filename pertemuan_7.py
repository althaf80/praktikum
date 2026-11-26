# Pertemuan ke-7
print(" ")
print(f'{'Pertemuan/Modul':<25} {'NIM':<15} {'Bagian':<15}')
print(f'{'7/9':<25} {'2605060039':<15} {'List':<15}')
print(" ")

# Program 9.1 List
print(f'{'='*15:<20} {'Program 9.1 List':<50}', '='*15)
print(" ")

# Kumpulan data numbers
data_angka = [1, 5, 2, 3]
print("Data angka =", data_angka)
# Kumpulan data string
data_string = ["Gopal", "Tomi", "Jason"]
print("Data string =", data_string)
# Kumpulan data boolean 
data_boolean = [True, False, True, True] 
print("Data boolean =", data_boolean)
# Kumpulan data campuran
data_campuran = ["Erwin", 188, True]
print("Data campuran =", data_campuran)
print(" ")

# Cara alternatif membuat list
print("--- Cara alternatif membuat list ---")
data_range = range(0,10,2) # range(start,stop,step) 
print("Data range =", data_range) 
data_range_list = list(data_range) 
print("Data range list =", data_range_list)
print(" ")

# Membuat list dengan for loop, list comprehension
print("--- Membuat list dengan for loop, list comprehension ---")
data_list_for = [i **2 for i in range(0,10)]
print("Data list for =", data_list_for)
print(" ")

# Membuat list pakai for dan if
print("--- Membuat list pakai for dan if  ---")

data_list_for_if = [i for i in range(0,10) if i !=5] 
print("Data list for if =", data_list_for_if)

data_list_for_if = [i for i in range(0,10) if i % 2 != 0]
print("Data list for if =", data_list_for_if)

data_list_for_if = [i for i in range(0,10) if i % 2 == 0]
print("Data list for if =", data_list_for_if)
print(" ")

# Program 9.2 Manipulasi List
print(f'{'='*15:<20} {'Program 9.2 Manipulasi List':<50}', '='*15)
print(" ")

# index 0(-3) 1(-2) 2(-1) 
data = ["Joko","Roy","Hakim"] 
# mengambil data dari list
data_0 = data[0] 
print(f"Data pertama (index 0) = {data_0}")
data_terakhir = data[-1] 
print(f"Data terakhir (index -1) = {data_terakhir}")
data_terakhir = data[2] 
print(f"Data terakhir (index 2) = {data_terakhir}")
# mengambil info jumlah data dalam list 
panjang_data = len(data) 
print(f"Panjang data = {panjang_data}")
print(" ")

# Menambahkan data ke list
print("--- Menambahkan data ke list ---")
print(f"Data list sebelum ditambah = {data}")
# Menambahkan data ke list sesuai posisi
# data.insert(posisi,item)
data.insert(1,"Dedi")
print(f"Sesudah ditambah data di index 1 = {data}")
# Menambahkan data di akhir list
data.append("Sasha")
print(f"Sesudah ditambah data di akhir list = {data}")
print(" ")
# Menambahkan list ke list
data_baru = ["@86steak","Lucky","@cyberleak77"]
print(f"Data baru = {data_baru}")
data.extend(data_baru)
print(f"Data gabungan = {data}")
print(" ")

# Mengubah data
print("--- Mengubah data dalam list ---")
print(f"Data list sebelum diubah = {data}")
# Mengubah data di index 2
data[2] = "@double_degree" 
print(f"Sesudah data di index 2 diubah = {data}")
print(" ")

# Menghapus data
print("--- Menghapus data dalam list ---")
print(f"Data list sebelum dihapus = {data}")
# Menghapus data 
data.remove("Joko")
print(f"Sesudah data 'Joko' dihapus = {data}")
# Menghapus data paling belakang 
data.pop() 
print(f"Sesudah data paling belakang dihapus = {data}")
print(" ")

# Program 9.3 Operasi List
print(f'{'='*15:<20} {'Program 9.3 Operasi List':<50}', '='*15)
print(" ")

# Menghitung banyak data dalam list
print("--- Menghitung banyak data dalam list ---")
data_angka = [1,5,1,1,2,2,3,3,2,3,7,8,9,0]
print(f"Data angka = {data_angka}")
jumlah_data_3 = data_angka.count(3) 
jumlah_data_5 = data_angka.count(5)
print(f"Jumlah angka 3 = {jumlah_data_3}")
print(f"Jumlah angka 5 = {jumlah_data_5}")
print(" ")

# Menentukan posisi data dalam list
print("--- Menentukan posisi data dalam list ---")
data = ["Joko","Dedi","Roy","Hakim"]
print(f"Data = {data}")
index_joko = data.index("Joko") 
index_roy = data.index("Roy")
print(f"Index Joko = {index_joko}") 
print(f"index Roy = {index_roy}")
print(" ")

# Mengurutkan data dalam list
print("--- Mengurutkan data dalam list ---")

data_angka = [8, 32, 1, 22, 22, 1, 2, 2, 3]
print(f"Data angka sebelum di-sort = {data_angka}")
data_angka.sort()
print(f"Data angka sesudah di-sort = {data_angka}")

data_string = ["Eren", "Ada", "Adam", "Jazz"]
print(f"Data string sebelum di-sort = {data_string}")
data_string.sort()
print(f"Data string sesudah di-sort = {data_string}")

data_campuran = [188, "Erwin", "AoT", "Male", 39]
print(f"Data campuran sebelum di-sort = {data_campuran}") 
# data_campuran.sort()
# print(f"Data campuran sesudah di-sort = {data_campuran}")
print("Melakukan sort pada data campuran akan menghasilkan error not supported between instances of <str> and <int>.")
print(" ")

# Membalikkan (reverse) data dalam list
print("--- Membalikkan (reverse) data dalam list ---")

data_angka = [8, 32, 1, 22, 22, 1, 2, 2, 3]
print(f"Data angka sebelum di-reverse = {data_angka}")
data_angka.reverse()
print(f"Data angka sesudah di-reverse = {data_angka}")

data_string = ["Eren", "Ada", "Adam", "Jazz"]
print(f"Data string sebelum di-reverse = {data_string}")
data_string.reverse()
print(f"Data string sesudah di-reverse = {data_string}")

data_campuran = [188, "Erwin", "AoT", "Male", 39]
print(f"Data campuran sebelum di-reverse = {data_campuran}") 
data_campuran.reverse()
print(f"Data campuran sesudah di-reverse = {data_campuran}")
print("Melakukan reverse pada data campuran TIDAK akan menghasilkan error not supported between instances of <str> and <int> layaknya sort.")
print(" ")

# Program 9.4 Nested List
print(f'{'='*15:<20} {'Program 9.4 Nested List':<50}', '='*15)
print(" ")

data_0 = [1,2]
data_1 = [3,4]

data_list_biasa = [1,2,3,4]
print(f"Data list biasa = {data_list_biasa}")
list_2D = [data_0, data_1, 6,7] 
print(f"Data list 2D = {list_2D}")
print(" ")

# Contoh penggunaan nested list
print("--- Contoh penggunaan nested list ---")

player_0 = ["Erwin", 39, "Male"] 
player_1 = ["Mika", 19, "Female"] 
player_2 = ["House", 56, "Male"]

player_list = [player_0, player_1, player_2]
print(f"Player list = {player_list}")
print(" ")

for i in player_list:
	print(f"Name = {i[0]}")
	print(f"Age = {i[1]}")
	print(f"Gender = {i[2]}")
print(" ")

# Latihan
print(f'{'='*15:<20} {'Latihan':<50}', '='*15)
print(" ")

# NOMOR 1
print("--- NOMOR 1 ---")
# Diberikan list berikut.
kendaraan = ['motor', 'mobil', 'sepeda', 'bus']
print(kendaraan)
# a. Tambahkan 'truk' di akhir list.
kendaraan.append('truk')
print(f"a. Data kendaraan = {kendaraan}")
# b. Sisipkan 'becak' pada index ke-1.
kendaraan.insert(1,'becak')
print(f"b. Data kendaraan = {kendaraan}")
# c. Hapus data yang berada paling belakang dari list tersebut.
kendaraan.pop()
print(f"c. Data kendaraan = {kendaraan}")
# d. Ubah elemen 'sepeda' menjadi 'skuter'.
kendaraan[3] = 'skuter'
print(f"d. Data kendaraan = {kendaraan}")
# e. Tampilkan informasi jumlah total data di dalam list tersebut.
banyak_kendaraan = len(kendaraan)
print(f"e. Banyak kendaraan = {banyak_kendaraan}")
print(" ")

# NOMOR 2
print("--- NOMOR 2 ---")
# Diberikan list berikut.
angka = [75, 80, 90, 75, 85, 100, 65]
print(angka)
# a. Cari tahu di indeks ke berapa skor 100 berada.
print("a. Cari tahu di indeks ke berapa skor 100 berada.")
index_100 = angka.index(100)
print(f"Index 100 = {index_100}")
# b. Hitung ada berapa banyak siswa yang mendapatkan skor 75.
print("b. Hitung ada berapa banyak siswa yang mendapatkan skor 75.")
banyak_75 = angka.count(75)
print(f"Banyak siswa yang mendapatkan skor 75 = {banyak_75}")
# c. Urutkan list skor ujian tersebut dari nilai terkecil hingga terbesar.
print("c. Urutkan list skor ujian tersebut dari nilai terkecil hingga terbesar.")
angka.sort()
print(f"Skor ujian yang diurutkan = {angka}")
# d. Balikkan urutan list yang sudah diurutkan tersebut sehingga menjadi dari terbesar ke terkecil.
print("d. Balikkan urutan list yang sudah diurutkan tersebut sehingga menjadi dari terbesar ke terkecil.")
angka.reverse()
print(f"Skor ujian yang dibalikkan = {angka}")
print(" ")

# NOMOR 3
print("--- NOMOR 3 ---")
menu_utama = ["Nasi Goreng", "Mie Ayam"]
menu_tambahan = ["Kerupuk", "Es Teh"]
# Gabungkan menu_tambahan ke dalam menu_utama menggunakan fungsi, kemudian tampilkan hasil dari data gabungan tersebut.
print("Gabungkan menu_tambahan ke dalam menu_utama menggunakan fungsi, kemudian tampilkan hasil dari data gabungan tersebut.")

def gabungkan_menu(menu_utama,menu_tambahan):
    menu_utama.extend(menu_tambahan)
    return menu_utama
    
menu_gabungan = gabungkan_menu(menu_utama, menu_tambahan)
print(f"Menu gabungan = {menu_gabungan}")
print(" ")

# NOMOR 4
print("--- NOMOR 4 ---")
# Diberikan data nested list berupa informasi nama barang dan harganya:
print("Diberikan data nested list berupa informasi nama barang dan harganya:")
data_barang = [["Buku", 5000], ["Pensil", 2000], ["Penggaris", 
3000]]
print(f"Data barang = {data_barang}")
# a. Tampilkan harga dari "Pensil" (yaitu 2000) dengan memanggil indeks baris dan kolom yang spesifik dari list tersebut.
print('a. Tampilkan harga dari "Pensil" (yaitu 2000) dengan memanggil indeks baris dan kolom yang spesifik dari list tersebut.')
harga_pensil = data_barang[1][1]
print(f"Harga pensil = {harga_pensil}")
# b. Gunakan perulangan untuk membaca data satu per satu, lalu tampilkan output dengan format: "Nama: [nama barang], Harga: [harga]" untuk setiap elemen di dalamnya.
print('b. Gunakan perulangan untuk membaca data satu per satu, lalu tampilkan output dengan format: "Nama: [nama barang], Harga: [harga]" untuk setiap elemen di dalamnya.')
for i in data_barang:
  print(f"Nama: {i[0]}")
  print(f"Harga: {i[1]}")
