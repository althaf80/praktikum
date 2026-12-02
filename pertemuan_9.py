# Pertemuan ke-9
print(' ')
print(f'{'Pertemuan/Modul':<20} {'NIM':<15} {'Bagian':<50}')
print(f'{'9/11':<20} {'2605060039':<15} {'Multi Keys dan Nesting Dictionary':<50}')
print(' ')

# ============================================================
# Program 1 Multi-Keys
print('='*102)
print(f'{'='*20:<20} {'Program 1 Multi-Keys':^60} {'='*20:<20}')
print(' ')

nilai_mahasiswa = {
  ('2026010', 'KALKULUS') : 90,
  ('2026015', 'FISIKA') : 85,
  ('2026020', 'BASIS_DATA'): 90
}
for key in nilai_mahasiswa:
  print(f'Nilai {key} = {nilai_mahasiswa[key]}')
print(' ')
# Akan KeyError:
# print(nilai_mahasiswa['2026010'])

# ============================================================
# Program 11.1 Multi Keys & Nesting Dictionary
print('='*102)
print(f'{'='*20:<20} {'Program 11.1 Multi Keys dan Nesting Dictionary':^60} {'='*20:<20}')
print(' ')

import datetime # import datetime berfungsi untuk memuat modul bawaan Python yang dipakai membuat, membaca, membandingkan, dan memanipulasi data tanggal serta waktu. Karena bukan fungsi bawaan yang aktif otomatis seperti len(), modul ini perlu di-import dulu sebelum kelas dan metodenya dipakai di program.

# Contoh 1
print('> Contoh 1')
print(' ')

# Dictionary
print('--- Dictionary ---')
print(' ')
mahasiswa_1 = {
    'nama' : 'Arlert',
    'nim' : '19022501',
    'sks_lulus' : 140,
    'beasiswa' : True,
    # 'lahir' : '2001-01-10'
    'lahir' : datetime.datetime(2001,1,10) # nama_modul.nama_kelas(argumen),
}
print('Dictionary mahasiswa_1 =', mahasiswa_1)
mahasiswa_2 = {
    'nama' : 'Yeager',
    'nim' : '19022502',
    'sks_lulus' : 100,
    'beasiswa' : False,
    # 'lahir' : '2001-02-02'
    'lahir' : datetime.datetime(2001,2,2) # nama_modul.nama_kelas(argumen)
}
print('Dictionary mahasiswa_2 =', mahasiswa_2)
mahasiswa_3 = {
    'nama' : 'Mina',
    'nim' : '19022520',
    'sks_lulus' : 130,
    'beasiswa' : True,
    # 'lahir' : '2000-10-10'
    'lahir' : datetime.datetime(2000,10,10) # nama_modul.nama_kelas(argumen) 
}
print('Dictionary mahasiswa_3 =', mahasiswa_3)
print(' ')

# Nested Dictionary
print('--- Nested Dictionary ---')
print('--- Dictionary yang Berisi Dictionary Lain ---')
print(' ')
daftar_mahasiswa = {
    'MAH001' : mahasiswa_1,
    'MAH002' : mahasiswa_2,
    'MAH003' : mahasiswa_3
}
print('Nested dictionary daftar_mahasiswa =', daftar_mahasiswa)
print(f'Isi key MAH001 = {daftar_mahasiswa['MAH001']}')
print(f'Isi key MAH002 = {daftar_mahasiswa['MAH002']}')
print(f'Isi key MAH003 = {daftar_mahasiswa['MAH003']}')
print(' ')

print('-'*54)
print(f'{'KEY':<10} {'Nama':<10} {'SKS Lulus':<10} {'Beasiswa':<10} {'Lahir':<10}')
print('-'*54)
for mahasiswa in daftar_mahasiswa: # Tidak ada method, Python akan mengambil key-nya, jadi 'mahasiswa' adalah key dari data_mahasiswa (yaitu 'MAH001', dst.)
  KEY = mahasiswa
  NAMA = daftar_mahasiswa[KEY]['nama'] # Putaran ke-1: mahasiswa berisi 'MAH001'. KEY menjadi 'MAH001'. Python membuka data_mahasiswa['MAH001'] (yang isinya sama dengan mahasiswa_1), lalu mengambil 'nama' ('Arlert'), 'sks_lulus' (140), dst., lalu mencetaknya satu baris.
  NIM = daftar_mahasiswa[KEY]['nim']
  SKS_LULUS = daftar_mahasiswa[KEY]['sks_lulus']
  BEASISWA = daftar_mahasiswa[KEY]['beasiswa']
  # LAHIR = daftar_mahasiswa[KEY]['lahir']
  LAHIR = daftar_mahasiswa[KEY]['lahir'].strftime('%Y-%m-%d')
  print(f'{KEY:<10} {NAMA:<10} {SKS_LULUS:<10} {BEASISWA:<10} {LAHIR:<10}')
print('-'*54)
print(' ')

# Contoh 2
print('> Contoh 2')
print(' ')

# Dictionary
print('--- Dictionary ---')
print(' ')
admin_1 = {
  'nama' : 'Owi',
  'nik' : '20142024',
  'periode' : 2,
  'petahana' : False,
  'lahir' : datetime.datetime(2007,10,20)
}
print('Dictionary admin_1 =', admin_1)
admin_2 = {
  'nama' : 'Owo',
  'nik' : '20242029',
  'periode' : 1,
  'petahana' : True,
  'lahir' : datetime.datetime(2008,10,20)
}
print('Dictionary admin_2 =', admin_2)
admin_3 = {
  'nama' : 'Bibi',
  'nik' : '19962026',
  'periode' : 6,
  'petahana' : True,
  'lahir' : datetime.datetime(2009,6,18)
}
print('Dictionary admin_3 =', admin_3)
print(' ')

# Nested Dictionary
print('--- Nested Dictionary ---')
print('--- Dictionary yang Berisi Dictionary Lain ---')
print(' ')
daftar_admin = {
  'ADMIN_001' : admin_1,
  'ADMIN_002' : admin_2,
  'ADMIN_003' : admin_3
}
print('Nested dictionary daftar_admin =', daftar_admin)
print(f'Isi key ADMIN_001 = {daftar_admin['ADMIN_001']}')
print(f'Isi key ADMIN_002 = {daftar_admin['ADMIN_002']}')
print(f'Isi key ADMIN_003 = {daftar_admin['ADMIN_003']}')
print(' ')

print('-'*65)
print(f'{'KEY':<10} {'NAMA':<10} {'NIK':<10} {'PERIODE':<10} {'PETAHANA':<10} {'LAHIR':<10}')
print('-'*65)
for key in daftar_admin:
  nama = daftar_admin[key]['nama']
  nik = daftar_admin[key]['nik']
  periode = daftar_admin[key]['periode']
  petahana = daftar_admin[key]['petahana']
  lahir = daftar_admin[key]['lahir'].strftime('%Y-%m-%d')
  print(f'{key:<10} {nama:<10} {nik:<10} {periode:<10} {petahana:<10} {lahir:<10}')
print('-'*65)
print(' ')

# ============================================================
# Program 11.2 Latihan Dictionary Bagian 1
print('='*102)
print(f'{'='*20:<20} {'Program 11.2 Latihan Dictionary Bagian 1':^60} {'='*20:<20}')
print(' ')

mahasiswa_template = {
  'nama' : 'nama',
  'nim' : 0,
  'sks_lulus' : 0,
  'lahir' : datetime.datetime(1999,12,31)
}
print('Dictionary mahasiswa_template =',mahasiswa_template)
print(' ')

print('-'*35)
print(f'{'SELAMAT DATANG':^35}')
print(f'{'MAHASISWA':^35}')
print('-'*35)
mahasiswa = dict.fromkeys(mahasiswa_template.keys()) # Dibaca: Buatlah sebuah dictionary baru bernama mahasiswa, yang seluruh key-nya disalin dari key yang ada di dalam mahasiswa_template, dengan isi nilai (value) awal semuanya kosong (None).
print('Dictionary mahasiswa =', mahasiswa)
mahasiswa['nama'] = input('Nama mahasiswa: ')
mahasiswa['nim'] = input('NIM: ')
mahasiswa['sks_lulus'] = int(input('SKS lulus: '))
tahun_lahir = int(input('Tahun lahir (YYYY): '))
bulan_lahir = int(input('Bulan lahir (1-12): '))
tanggal_lahir = int(input('Tanggal lahir (1-31): '))
mahasiswa['lahir'] = datetime.datetime(tahun_lahir, bulan_lahir, tanggal_lahir)
print('Dictionary mahasiswa =', mahasiswa)
print(' ')

for key in mahasiswa:
  if key == 'lahir':
    print(f'{key:<10} = {mahasiswa[key].strftime('%Y-%m-%d'):<10}')
  else:
    print(f'{key:<10} = {mahasiswa[key]:<10}')    
print(' ')

# ============================================================
# Program 11.3 Latihan Dictionary Bagian 2
print('='*102)
print(f'{'='*20:<20} {'Program 11.3 Latihan Dictionary Bagian 2':^60} {'='*20:<20}')
print(' ')

import datetime # Untuk mengolah data tanggal dan waktu, agar bisa membuat tanggal lahir (misalnya datetime.datetime(2004, 8, 17)) dan memformatnya dengan .strftime().
import os # Untuk berinteraksi dengan sistem operasi (Windows/Mac/Linux). Dalam program input data seperti ini, biasanya dipakai untuk membersihkan layar terminal agar rapi menggunakan os.system("cls") (Windows) atau os.system("clear") (Mac/Linux).
import string # Menyediakan kumpulan karakter teks siap pakai (seperti semua huruf besar A-Z, huruf kecil a-z, atau angka 0-9) tanpa perlu mengetiknya secara manual.
import random # Untuk menghasilkan nilai acak. Biasanya digabungkan dengan modul string untuk membuat kode unik/ID acak otomatis sebagai key utama pada dictionary (contoh: 'KODE82').

mahasiswa_template = {
  'nama' : 'nama',
  'nim' : '0',
  'sks_lulus' : 0,
  'lahir' : datetime.datetime(2001,12,31)
}
data_mahasiswa = {} # Menyiapkan wadah (dictionary kosong) sebelum looping dimulai karena nanti akan digunakan oleh looping tersebut.
                    # Jika tidak disiapkan dahulu, maka loop di bawah akan error (NameError: name 'data_mahasiswa' is not defined) karena data tersebut belum dideklarasikan.
                    # Data harus berada di luar loop agar terus tersimpan dan ter-update secara global, kalau di dalam loop nanti malah akan terus di-reset ke nilai awalnya (yaitu kosongan) setiap perulangan dijalankan.
print('Dictionary mahasiswa_template =', mahasiswa_template)
print('Dictionary/nested dictionary data_mahasiswa =', data_mahasiswa)
print(' ')

while True: # Struktur perulangan (loop) yang berjalan tanpa henti karena kondisinya selalu bernilai benar (True). Perulangan ini akan terus mengulang blok kode di dalamnya sampai dihentikan secara eksplisit, biasanya menggunakan pernyataan break atau return.
  
  # os.system("cls") # Untuk membersihkan layar terminal atau console di Windows.
  # os.system("clear") # Untuk membersihkan layar terminal atau console di macOS.
  
  print('-'*20)
  print(f'{'SELAMAT DATANG':^20}')
  print(f'{'MAHASISWA':^20}')
  print('-'*20)
  
  mahasiswa = dict.fromkeys(mahasiswa_template.keys()) # Membuat dictionary baru bernama mahasiswa yang menyalin semua key (kunci) dari mahasiswa_template, dengan isi value (nilai) awalnya None (kosong).
  print('Dictionary mahasiswa =', mahasiswa)
  mahasiswa['nama'] = input('Nama mahasiswa: ')
  mahasiswa['nim'] = input('NIM mahasiswa: ')
  mahasiswa['sks_lulus'] = int(input('SKS lulus: '))
  TAHUN_LAHIR = int(input('Tahun lahir (YYYY): '))
  BULAN_LAHIR = int(input('Bulan lahir (1-12): '))
  TANGGAL_LAHIR = int(input('Tanggal lahir (1-31): '))
  mahasiswa['lahir'] = datetime.datetime(TAHUN_LAHIR, BULAN_LAHIR, TANGGAL_LAHIR)
  print('Dictionary mahasiswa =', mahasiswa)
  KEY = ''.join((random.choice(string.ascii_uppercase) for i in range(3))) # Buat 3 huruf kapital secara acak, gabungkan menjadi satu teks tanpa spasi, lalu simpan ke variabel KEY.
  data_mahasiswa.update({KEY:mahasiswa}) # Masukkan dictionary mahasiswa ke dalam nested dictionary data_mahasiswa dengan menggunakan KEY sebagai kunci dan dictionary mahasiswa sebagai nilainya.
  print('Nested dictionary data_mahasiswa =', data_mahasiswa)
  print(' ')
  
  print('-'*54)
  print(f'{'KEY':<5} {'Nama':<15} {'NIM':<10} {'SKS Lulus':<10} {'Lahir':<10}')
  print('-'*54)
  
  for mahasiswa in data_mahasiswa:
    KEY = mahasiswa
    
    NAMA = data_mahasiswa[KEY]['nama']
    NIM = data_mahasiswa[KEY]['nim']
    SKS = data_mahasiswa[KEY]['sks_lulus']
    LAHIR = data_mahasiswa[KEY]['lahir'].strftime("%x")
    
    print(f'{KEY:<5} {NAMA:<15} {NIM:<10} {SKS:<10} {LAHIR:<10}')
  print(' ')
  
  is_done = input('Tambah mahasiswa (y/n)? ')
  print(' ')
  if is_done == 'n':
    break

print('Akhir dari program. Terima kasih telah meng-input data.')
print(' ')

# ============================================================
# Latihan
print('='*100)
print(f'{'='*20:<20}{'Latihan':^60}{'='*20:<20}')
print(' ')

# Buatlah program sistem manajemen perpustakaan sederhana (menambahkan dan menampilkan buku baru ke dalam sistem) menggunakan konsep multi-keys dan nesting dictionary dengan format:
# - KEYS
# - JUDUL BUKU
# - PENULIS
# - TAHUN TERBIT
# - TANGGAL TERAKHIR PINJAM
# - STATUS (TERSEDIA / TIDAK)

import datetime

# ------ Dictionary awal ------
print('--- Dictionary awal ---')
buku_1 = {
  'judul':'The Political Win Streak',
  'penulis':'Owi Soloman',
  'tahun_terbit':'2024',
  'peminjaman_terakhir':datetime.datetime(2026,9,19).strftime('%Y-%m-%d'), # strftime adalah String Format Timd
  'ketersediaan':True
}
print('Dictionary buku_1 =',buku_1)
buku_2 = {
  'judul':'World Admin 101',
  'penulis':'Bibi Yahoo',
  'tahun_terbit':'2021',
  'peminjaman_terakhir':datetime.datetime(2026,10,31).strftime('%Y-%m-%d'),
  'ketersediaan':True
}
print('Dictionary buku_2 =',buku_2)
buku_3 = {
  'judul':'99 Signs She Is a Chinese Spy',
  'penulis':'Jensen Greedia',
  'tahun_terbit':'2026',
  'peminjaman_terakhir':datetime.datetime(2026,11,25).strftime('%Y-%m-%d'),
  'ketersediaan':True
}
print('Dictionary buku_3 =',buku_3)
print(' ')

# ------ Nested dictionary awal ------
print('--- Nested dictionary awal ---')
daftar_buku = {
  'BOOK_001':buku_1,
  'BOOK_002':buku_2,
  'BOOK_003':buku_3
}
print('Nested dictionary daftar_buku =',daftar_buku)
for kunci in daftar_buku:
  print(f'Nilai {kunci} = {daftar_buku[kunci]}')
print(' ')

# ------ Daftar buku awal ------
print('--- Daftar buku awal ---')
print('-'*115)
print(f'{'Key':<10}{'Judul Buku':<35}{'Penulis Buku':<20}{'Tahun Terbit':<15}{'Peminjaman Terakhir':<20}{'Ketersediaan':<15}')
print('-'*115)
for kunci in daftar_buku:
  JUDUL = daftar_buku[kunci]['judul']
  PENULIS = daftar_buku[kunci]['penulis']
  TAHUN_TERBIT = daftar_buku[kunci]['tahun_terbit']
  PEMINJAMAN_TERAKHIR = daftar_buku[kunci]['peminjaman_terakhir']
  KETERSEDIAAN = daftar_buku[kunci]['ketersediaan']
  print(f'{kunci:<10}{JUDUL:<35}{PENULIS:<20}{TAHUN_TERBIT:<15}{PEMINJAMAN_TERAKHIR:<20}{str(KETERSEDIAAN):<15}')
print('-'*115)
print(' ')

# --- Sistem penambahan buku ---
print('--- Sistem penambahan buku ---')
# buku_template = {
  # 'judul':'Ini judul buku',
  # 'penulis':'Ini penulisnya',
  # 'tahun_terbit':'Ini tahun terbitnya',
  # 'peminjaman_terakhir':datetime.datetime(2001,12,25),
  # 'ketersediaan':False
# }
# print('Dictionary template_buku =',buku_template)
# buku_untuk_ditambah = {}
# print('Dictionary/nested dictionary buku_untuk_ditambah =',buku_untuk_ditambah)
# print(' ')

while True:
  
  print('-'*30)
  print(f'{'SISTEM PENAMBAHAN':^30}')
  print(f'{'BUKU PERPUSTAKAAN':^30}')
  print('-'*30)

  # buku = dict.fromkeys(buku_template.keys())
  buku = dict.fromkeys(buku_1.keys())
  print('Dictionary buku =',buku)
  buku['judul'] = input('Judul buku: ')
  buku['penulis'] = input('Penulis buku: ')
  buku['tahun_terbit'] = input('Tahun terbit buku: ')
  TAHUN_PEMINJAMAN_TERAKHIR = int(input('Tahun peminjaman terakhir: '))
  BULAN_PEMINJAMAN_TERAKHIR = int(input('Bulan peminjaman terakhir (1-12): '))
  TANGGAL_PEMINJAMAN_TERAKHIR = int(input('Tanggal peminjaman terakhir (1-31): '))
  buku['peminjaman_terakhir'] = datetime.datetime(TAHUN_PEMINJAMAN_TERAKHIR,BULAN_PEMINJAMAN_TERAKHIR,TANGGAL_PEMINJAMAN_TERAKHIR).strftime('%Y-%m-%d')
  while True:
    KETERSEDIAAN = input('Ketersediaan (y/n): ').lower()
    if KETERSEDIAAN == 'y' or KETERSEDIAAN == 'n':
      break
    else:
      print('Input tidak valid! Harap masukkan input yang valid (y/n).')
  buku['ketersediaan'] = (KETERSEDIAAN == 'y')
  # print(buku['ketersediaan'])
  # print(f'{buku['ketersediaan']}')
  # print(f'{buku['ketersediaan']:<10}')
  # print(type(buku['ketersediaan']))
  print('Dictionary buku =',buku)
  for kunci in buku:
    print(f'{kunci:<20} = {buku[kunci]:<20}')
  nomor_buku = len(daftar_buku) + 1
  KEY = f'BUKU_{nomor_buku:03d}' # Buat sebuah teks dengan format BUKU_ diikuti nilai variabel nomor_buku yang ditampilkan sebagai angka 3 digit, tambahkan angka nol di depan jika jumlah digit belum mencapai 3 digit, lalu simpan ke variabel KEY.
  # buku_untuk_ditambah.update({KEY:buku})
  daftar_buku.update({KEY:buku})
  print('Nested dictionary daftar_buku =',daftar_buku)
  for kunci in daftar_buku:
    print(f'{kunci:<20} = {str(daftar_buku[kunci]):<20}') # daftar buku harus di-str-kan agar tidak error.
  print(' ')

  print('-'*115)
  print(f'{'Key':<10}{'Judul Buku':<35}{'Penulis Buku':<20}{'Tahun Terbit':<15}{'Peminjaman Terakhir':<20}{'Ketersediaan':<15}')
  print('-'*115)
  for kunci in daftar_buku:
    print(f'{kunci:10}{daftar_buku[kunci]['judul']:<35}{daftar_buku[kunci]['penulis']:<20}{daftar_buku[kunci]['tahun_terbit']:<15}{daftar_buku[kunci]['peminjaman_terakhir']:<20}{str(daftar_buku[kunci]['ketersediaan']):<15}')
  print('-'*115)
  while True:
    tambah_buku = input('Tambah buku (y/n)? ').lower()
    if tambah_buku == 'y':
      break
    elif tambah_buku == 'n':
      break
    else:
      print('Input tidak valid! Harap masukkan input yang valid (y/n).')
  print(' ')
  if tambah_buku == 'n':
    break

print('Akhir dari program.')
print('Terima kasih telah menggunakan sistem penambahan buku perpustakaan.')
print(' ')