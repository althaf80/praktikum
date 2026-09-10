            # Percobaan

        # Program 3.1 Menampilkan output dari operasi aritmatika sederhana
a = 33
b = 66
# Operasi Penjumlahan (+)
hasil = a + b
print(a, '+', b, '=', hasil)
# Operasi Pengurangan (-)
hasil = a - b
print(a, '-', b, '=', hasil)
# Operasi Perkalian (*)
hasil = a * b
print(a, '*', b, '=', hasil)
# Operasi Pembagian (/)
hasil = a / b
print(a, '/', b, '=', hasil)
# Operasi Eksponen (Pangkat: **)
hasil = a ** b
print(a, '**', b, '=', hasil)
# Operasi Modulus (%) [modulus: sisa hasil bagi]
hasil = a & b
print(a, '&', b, '=', hasil)
# Operasi Floor Division (//)
hasil = a // b
print(a, '//', b, '=', hasil)

        # Program 3.2 Konversi Celsius ke satuan lain
print("\nProgram Konversi Temperatur\n")
# Input suhu dalam Celsius
celsius = float(input('Masukan suhu dalam Celsius : '))
print('suhu adalah', celsius, '°C')
# Konversi ke Reamur
reamur = 4/5 * celsius
print('Suhu dalam Reamur adalah ', reamur, '°R')
# Konversi ke Fahrenheit
fahrenheit = 9/5 * celsius + 32
print('Suhu dalam Fahrenheit adalah ', fahrenheit, '°F')
# Konversi ke Kelvin
kelvin = celsius + 273
print('Suhu dalam Kelvin adalah ', kelvin, '°K')

        # Program 3.3 Operasi komparasi [perbandingan] [setiap hasilnya adalah boolean: True / False]
# > , < , >= , <= , == , != , is , is not

a = 6
b = 3

# lebih dari (>)
print('\n====== lebih dari (>)')
hasil = a > b
print(a,'>',b,'=',hasil)

# kurang dari (<)
print('\n====== kurang dari (<)')
hasil = a < b
print(a,'<',b,'=',hasil)

# lebih dari atau sama dengan (>=)
print('\n====== lebih dari atau sama dengan (>=)')
hasil = a >= b
print(a,'>=',b,'=',hasil)

# kurang dari atau sama dengan (<=)
print('\n====== kurang dari atau sama dengan (<=)')
hasil = a <= b
print(a,'<=',b,'=',hasil)

# sama dengan (==) [apakah dua variabel bernilai sama]
print('\n====== sama dengan (==)')
hasil = a == b
print(a,'==',b,'=',hasil)

# tidak sama dengan (!=) [apakah dua variabel bernilai berbeda]
print('\n====== tidak sama dengan (!=)')
hasil = a != b
print(a,'!=',b,'=',hasil)

# 'is' sebagai komparasi obj identity (bukan literal) - Array
x = 5 # ini adalah assignment membuat object
y = 5
print('\n====== (is)')
hasil = x is y
print('x is y =',hasil)

# 'is not' sebagai komparasi obj identity (bukan literal) - Array
x = 5 # ini adalah assignment membuat object
y = 10
print('\n====== (is not)')
hasil = x is not y
print('x is not y =',hasil, '\n')

            # Latihan
    # Diberikan sebuah bangunan dengan nilai berikut:
        # • Panjang = 12
        # • Lebar = 5
        # • Tinggi 8
    # a. Hitunglah luas, volume dan keliling dari bangunan tersebut!
    # b. Apakah luas bangunan tersebut lebih luas dari 50?
    # c. Apakah volume tersebut bernilai 480?
    # d. Jawab pertanyaan di atas menggunakan program!

length = 12
width = 5
height = 8

    # Soal a: Luas, Volume, dan Keliling Bangunan
# Menghitung luas
area = (2 * length * height) + (2 * length * width) + (2 * width * height)
print('Luas bangunan =', area)
# Menghitung volume
volume = length * width * height
print('Volume bangunan =', volume)
# Menghitung keliling
perimeter = (4 * length) + (4 * width) + (4 * height)
print('Keliling bangunan =', perimeter)

# Soal b: Apakah luas bangunan lebih dari 50?
print('\n====== Apakah luas bangunan lebih dari (>) 50?')
hasil = area > 50
print(area,'>',50,'=',hasil)

# Soal c: Apakah volume bangunan sama dengan 480?
print('\n====== Apakah volume bangunan sama dengan (==) 480?')
hasil = volume == 480
print(volume,'==',480,'=',hasil)
