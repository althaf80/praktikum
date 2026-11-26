# Pertemuan ke-8
print(' ')
print(f'{'Pertemuan/Modul':<25} {'NIM':<15} {'Bagian':<50}')
print(f'{'8/10':<25} {'2605060039':<15} {'Tuples, Sets, Dictionary':<50}')
print(' ')

# ============================================================
# Program 10.1 Tuples dan Sets
print('============================================================')
print(f'{'='*15:<20} {'Program 10.1 Tuples dan Sets':<50}', '='*15)
print(' ')

# List
# Menggunakan kurung siku
data_list = [10,2,4,3,2]
print(f'Data list = {data_list}')
print(f'Data list index 1 = {data_list[1]}')
data_list[1] = 'Daylight'
print(f'Data list sesudah index 1 diubah = {data_list}')
data_list.append('Tom')
print(f'Data list sesudah ditambah data di akhir = {data_list}')
print(' ')

# Tuples
data_tuples = (7,8,10,11)
print(f'Data tuples = {data_tuples}')
print(f'Data tuples index 1 = {data_tuples[1]}')
# Tidak bisa diubah-ubah, kode di bawah error 'tuple' object does not support item assignment
# data_tuples[1] = 'Daylight'
# data_tuples.append('Tom')
print('Data tuples tidak dapat diubah-ubah.')
print(' ')

# Sets (himpunan)
data_sets = {10,7,3,2,7,10,5}
print(f'Data sets = {data_sets}')
# Tidak terurut dan tidak memiliki index pasti, kode di bawah error 'set' object is not subscriptable
# print(data_sets[0])
print('Data sets tidak terurut dan tidak memiliki index pasti.')
print(' ')

# ============================================================
# Program 10.2 Dictionary
print('============================================================')
print(f'{'='*15:<20} {'Program 10.2 Dictionary':<50}', '='*15)
print(' ')

data_list = ['Kruger', 'Nuh', 'Erwin', 'Adam', '@spinojustice66']
print(f'Data list = {data_list}')
print(f'Data list index 2 = {data_list[2]}')
print(' ')

data_dictionary = {
  'key' : 'value',
  'Leader' : 'Erwin',
  'Firstborn' : 'Adam',
  'Hacker' : '@spinojustice66',
  'Titan' : 'Kruger',
  'Guide' : 'Nuh'
}

print(f'Data dictionary = {data_dictionary}')
print(f'key : {data_dictionary['key']}')
print(f'Leader : {data_dictionary['Leader']}')
print(f'Hacker : {data_dictionary['Hacker']}')
print(' ')

# ============================================================
# Program 10.3 Operasi Dictionary
print('============================================================')
print(f'{'='*15:<20} {'Program 10.3 Operasi Dictionary':<50}', '='*15)
print(' ')

data_dictionary = {
  'key' : 'value',
  'Leader' : 'Erwin',
  'Firstborn' : 'Adam',
  'Hacker' : '@spinojustice66',
  'Titan' : 'Kruger',
  'Guide' : 'Nuh'
}
print(f'Data dictionary = {data_dictionary}')
print(' ')

# Menentukan panjang dictionary
panjang_dictionary = len(data_dictionary)
print(f'Panjang dictionary = {panjang_dictionary}')
print(' ')

# Mengecek key exist atau tidak
print("--- Mengecek key dan value exist atau tidak ---")
key = 'Titan'
check_key = key in data_dictionary
print(f'Key {key} ada di data dictionary = {check_key}')
# Mengecek value exist atau tidak
value = 'Adam'
check_value = value in data_dictionary.values()
print(f'Value {value} ada di data dictionary = {check_value}')
print(' ')

# Mengakses (read) value dengan get
print("--- Mengakses (read) value dengan get ---")
print('Dengan cara biasa, Guide :', data_dictionary['Guide'])
print('Dengan get, Guide :', data_dictionary.get('Guide'))
# Mengakses (read) value disertai message jika tidak ditemukan
print("--- Mengakses (read) value disertai message jika tidak ditemukan ---")
print('Dengan message, Burger :', data_dictionary.get('Burger','Key tidak ditemukan!'))
print('Tanpa message, Burger :', data_dictionary.get('Burger'))
print(' ')

# Meng-update data
print('--- Meng-update data ---')
# Cara 1
print('Cara 1')
data_dictionary['Leader'] = 'Hange'
data_dictionary['Legend'] = 'Erwin'
print(f'Data dictionary setelah diubah dan ditambah = {data_dictionary}')
# Cara 2
print('Cara 2')
data_dictionary.update({'Leader' : 'Arlert'})
data_dictionary.update({'Ace' : 'Levi'})
print(f'Data dictionary setelah diubah dan ditambah = {data_dictionary}')
print(' ')

# Menghapus data
print('--- Menghapus data ---')
del data_dictionary['Guide']
del data_dictionary['Firstborn']
del data_dictionary['Titan']
print(f'Data dictionary setelah ada yang dihapus = {data_dictionary}')
print(' ')

# ============================================================
# Program 10.4 Looping Dictionary
print('============================================================')
print(f'{'='*15:<20} {'Program 10.4 Looping Dictionary':<50}', '='*15)
print(' ')

profesi = {
  'dr.' : 'Dokter',
  'Dr.' : 'Doktor',
  'Apt.' : 'Apoteker',
  'Gr.' : 'Guru',
  'Ir.' : 'Insinyur'
}
print(f'Data profesi = {profesi}')
print(' ')

# Looping sederhana, yang keluar hanya key
print('--- Looping sederhana, yang keluar hanya key ---')
for i in profesi: # ketika kamu melakukan perulangan (for) langsung pada sebuah dictionary tanpa tambahan method apa pun, Python secara otomatis hanya mengambil key-nya saja.
  print(i) # Pada kode Python di samping, variabel i adalah key-nya (yaitu 'dr.', 'Dr.', dst.)
print('Ketika kamu melakukan perulangan (for) langsung pada sebuah dictionary tanpa tambahan method apa pun, Python secara otomatis hanya mengambil key-nya saja.')
print("Pada kode Python di atas, variabel i adalah key-nya (yaitu 'dr.', 'Dr.', dst.).")
print(' ')

# Looping untuk mengambil key
print('--- Looping untuk mengambil key (hasilnya sama dengan looping sederhana) ---')
key = profesi.keys()
print(f'Key = {key}')
# Cara 1
print('> Cara 1')
for i in key:
  print(i) 
# Cara 2
print('> Cara 2')
for i in profesi.keys():
  print(i)
print(' ')

# Looping untuk mengambil value
print('--- Looping untuk mengambil value ---')
value = profesi.values()
print(f'Value = {value}')
# Cara 1
print('> Cara 1')
for i in value:
  print(i)
# Cara 2
print('> Cara 2')
for i in profesi.values():
  print(i)
# Cara 3
print('> Cara 3')
for i in profesi.keys():
  print(profesi.get(i)) # profesi.get(i) mencari dan mengambil nilai (value) yang berpasangan dengan key tersebut
print(' ')

# Looping untuk mengambil item
print('--- Looping untuk mengambil item ---')
item = profesi.items()
print(f'Item = {item}')
# Cara 1
print('> Cara 1')
for i in item:
  print(i)
# Cara 2
print('> Cara 2')
for i in profesi.items():
  print(i)
# Cara 3
print('> Cara 3')
for key, value in item:
  print(key, value)
# Cara 4
print('> Cara 4')
for key, value in profesi.items():
  print(key, value)
print(' ')

# ============================================================
# Latihan
print('============================================================')
print(f'{'='*15:<20} {'Latihan':<50}', '='*15)
print(" ")

# NOMOR 1. Tuples
print('--- NOMOR 1. Tuples ---')
# a. Buatlah sebuah Tuple bernama mahasiswa yang berisi 3 data diri Anda: ("Nama", "NIM", "Prodi").
print('a. Buatlah sebuah Tuple bernama mahasiswa yang berisi 3 data diri Anda: ("Nama", "NIM", "Prodi").')
mahasiswa = ('Adifvano Althaf', 2605060039, 'Teknologi Informasi')
# b. Tampilkan data NIM dan Prodi ke layar dengan cara mengakses indeksnya.
print('b. Tampilkan data NIM dan Prodi ke layar dengan cara mengakses indeksnya.')
print(f'Nama = {mahasiswa[0]}')
print(f'NIM = {mahasiswa[1]}')
print(f'Prodi = {mahasiswa[2]}')
# c. Coba jalankan kode mahasiswa[2] = "Teknologi Informasi". Amati pesan error yang muncul, lalu jelaskan mengapa hal tersebut terjadi.
print('c. Coba jalankan kode mahasiswa[2] = "Teknologi Informasi". Amati pesan error yang muncul, lalu jelaskan mengapa hal tersebut terjadi.')
# mahasiswa[2] = 'Teknologi Informasi'
print('Kode di atas mengakibatkan error "tuple" object does not support item assignment karena data tuples bersifat immutable (tidak dapat diubah).')
# d. Buatlah sebuah Set bernama nilai_angka dari barisan angka berikut: 10, 4, 3, 2, 4, 10, 7, 5. Cetak nilai_angka ke layar dan jelaskan apa yang terjadi pada angka 10 dan 4 yang ditulis dua kali!
print('d. Buatlah sebuah Set bernama nilai_angka dari barisan angka berikut: 10, 4, 3, 2, 4, 10, 7, 5. Cetak nilai_angka ke layar dan jelaskan apa yang terjadi pada angka 10 dan 4 yang ditulis dua kali!')
nilai_angka = {10, 4, 3, 2, 4, 10, 7, 5}
print(nilai_angka)
print('Angka 10 dan 4 yang ditulis dua kali akan dicetak sekali saja karena Set secara otomatis menghapus nilai yang kembar.')
print(' ')

# NOMOR 2. Manipulasi Dictionary
print('--- NOMOR 2. Manipulasi Dictionary ---')
# a. Buatlah sebuah dictionary bernama data_mahasiswa dengan pasangan key-value berikut.
# "nim": "240101"
# "nama": "Budi Santoso"
# "prodi": "Teknologi Informasi"
print('a. Buatlah sebuah dictionary bernama data_mahasiswa dengan pasangan key-value berikut.')
print('> "nim": "240101"')
print('> "nama": "Budi Santoso"')
print('> "prodi": "Teknologi Informasi"')
data_mahasiswa = {
  'nim' : '240101',
  'nama' : 'Budi Santoso',
  'prodi' : 'Teknologi Informasi'
}
for i in data_mahasiswa.items():
  print(i)
# b. Ubah nilai "prodi" menjadi "Sastra Mesin" sekaligus menambahkan key baru "angkatan" dengan nilai 2026.
print('b. Ubah nilai "prodi" menjadi "Sastra Mesin" sekaligus menambahkan key baru "angkatan" dengan nilai 2026.')
data_mahasiswa.update({'prodi' : 'Sastra Mesin'})
data_mahasiswa.update({'angkatan' : '2026'})
for i in data_mahasiswa.items():
  print(i)
# c. Hapus data "nim", lalu tampilkan hasil akhir dictionary ke layar.
print('c. Hapus data "nim", lalu tampilkan hasil akhir dictionary ke layar.')
del data_mahasiswa['nim']
for i in data_mahasiswa.items():
  print(i)
print(' ')

# NOMOR 3. Perulangan pada Dictionary
print('--- NOMOR 3. Perulangan pada Dictionary ---')
# a. Buatlah dictionary bernama keranjang dengan data harga buah berikut: {"apel": 5000, "pisang": 3000, "jeruk": 7000, "anggur": 15000}.
print('a. Buatlah dictionary bernama keranjang dengan data harga buah berikut: {"apel": 5000, "pisang": 3000, "jeruk": 7000, "anggur": 15000}.')
keranjang = {
  'apel' : 5000,
  'pisang' : 3000,
  'jeruk' : 7000,
  'anggur' : 15000
}
for i in keranjang.items():
  print(i)
# b. Gunakan perulangan untuk menampilkan setiap barang dan harganya dengan format: "Harga apel: Rp 5000".
print('b. Gunakan perulangan untuk menampilkan setiap barang dan harganya dengan format: "Harga apel: Rp 5000".')
for buah, harga in keranjang.items():
  print(f'Harga {buah}: Rp {harga}')
# c. Tampilkan total belanja.
print('c. Tampilkan total belanja.')
total_belanja = 0
for harga in keranjang.values():
  total_belanja += harga
  # tidak perlu return karena ini loop, bukan fungsi
print(f'Total belanja: Rp {total_belanja}')
