# Pertemuan ke-10
print(' ')
print(f'{'Pertemuan/Modul':<25} {'NIM':<15} {'Bagian':<50}')
print(f'{'10/12':<25} {'2605060039':<15} {'Fungsi':<50}')
print(' ')

# ============================================================
# Program 12.1 Pengenalan Fungsi
print('============================================================')
print(f'{'='*15:<20} {'Program 12.1 Pengenalan Fungsi':<50}', '='*15)
print(' ')

def hello():
    print('Hello, world!')
    print('Hello, admins!')
    print('Hello, members!')

hello()
print(' ')

# ============================================================
# Program 12.2 Fungsi dengan Argumen
print('============================================================')
print(f'{'='*15:<20} {'Program 12.2 Fungsi dengan Argumen':<50}', '='*15)
print(' ')

# def nama_fungsi(argumen):
#     badan fungsi 

def luasPersegiPanjang(panjang, lebar): # parameter itu opsional, tidak semua fungsi perlu
    luas = panjang * lebar
    print(f'Luasnya adalah {luas}.')

luasPersegiPanjang(10, 7)
luasPersegiPanjang(100, 35)
luasPersegiPanjang(5, 2)
print(' ')

def hidupMahasiswa(fakultas):
    print(f'Hidup mahasiswa {fakultas}!')

hidupMahasiswa('teknik')
hidupMahasiswa('pertanian')
hidupMahasiswa('FISIPOL')
print(' ')

def sapa(argument):
    daftar_peserta = argument.copy()
    for peserta in daftar_peserta:
        print(f'Selamat datang, {peserta}!')

kumpulan_mahasiswa = ['Budi', 'Tono', 'Joko']
sapa(kumpulan_mahasiswa)
print(' ')

# ============================================================
# Program 12.3 Fungsi dengan return
print('============================================================')
print(f'{'='*15:<20} {'Program 12.3 Fungsi dengan return':<50}', '='*15)
print(' ')

# template fungsi kembalian
# def nama_fungsi(argumen):
#     badan fungsi
#     return output

# Fungsi yang me-return satu nilai
print('--- Fungsi yang me-return satu nilai ---')

def luasLingkaran(jariJari):
    phi = 3.14
    returnThis = phi * (jariJari * jariJari)
    print(f'[fungsi luasLingkaran(jariJari)] Luas lingkaran adalah {returnThis}.')
    return returnThis # agar nilai (luas) dapat dikirim dari dalam fungsi ini ke bagian kode yang memanggilnya

luasSatu = luasLingkaran(10) # memanggil dan menyimpan hasil nilai return (returnThis) menjadi variabel global (luasSatu)
luasLima = luasSatu * 5
print(f'Luas lima lingkaran adalah {luasLima}.')
print(' ')

# Fungsi yang me-return lebih dari satu nilai
print('--- Fungsi yang me-return lebih dari satu nilai ---')

def operasiMatematika(bil_1, bil_2):
    tambah = bil_1 + bil_2
    kurang = bil_1 - bil_2
    kali = bil_1 * bil_2
    bagi = bil_1 / bil_2
    return tambah, kurang, kali, bagi

hasil = operasiMatematika(10,5)
print(hasil)
k, l, m, n = operasiMatematika(10,5)
print(k)
print(l)
print(m)
print(n)
print(' ')

# ============================================================
# Program 12.4 Default Argumen Fungsi
print('============================================================')
print(f'{'='*15:<20} {'Program 12.4 Default Argumen Fungsi':<50}', '='*15)
print(' ')

# def nama_fungsi(argumen = [nilai default])

def halo(nama = '(ini default argument)'):
    print(f'Halo, bagaimana kabarmu, {nama}?')

halo('Benjamin')
halo()
print(' ')

def sapa(nama, pesan = '(ini pesan default)'):
    # fungsi dengan satu input biasa dan hanya satu input dengan default argument
    print(f'Hai, {nama}. {pesan}')

sapa('Nanda','Selamat pagi. Harap baca pesanku semalam!')
sapa('Budi')
print(' ')

def sapa(nama = '(ini nama default)', pesan = '(ini pesan default)'):
    # fungsi dengan dua input dan keduanya memiliki default argument
    print(f'Hai, {nama}. {pesan}')

sapa()
print(' ')

# ===========================================================' '
# Latihan
print('============================================================')
print(f'{'='*15:<20} {'Latihan':<50}', '='*15)
print(' ')

# Buatlah program dengan input dan fungsi untuk menghitung:
print('Buatlah program dengan input dan fungsi untuk menghitung:')

# a. Luas persegi panjang
print('a. Luas persegi panjang')
def luasPersegiPanjang(p,l):
  L = p * l
  return L
luas = luasPersegiPanjang(10,5)
print('Luas =', luas)

# b. Volume persegi panjang
print('b. Volume balok')
def volumeBalok(p,l,t):
  v = p * l * t
  return v
volume = volumeBalok(10,5,3)
print('Volume =', volume)

# c. Luas lingkaran
print('c. Luas lingkaran')
def luasLingkaran(r):
  L = 3.14 * r**2
  return L
luas = luasLingkaran(10)
print('Luas =', luas)

# d. Volume bola
print('d. Volume bola')
def volumeBola(r):
  v = 4/3 * 3.14 * r**3
  return v
volume = volumeBola(10)
print('Volume =', volume)
