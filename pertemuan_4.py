# BAGIAN 4: OPERATOR LOGIKA (OPERATOR BOOLEAN), OPERATOR KOMPARASI (OPERATOR PERBANDINGAN), DAN CONDITIONAL STATEMENT (IF, ELSE, DAN ELIF)
print("# BAGIAN 4: OPERATOR LOGIKA (OPERATOR BOOLEAN), OPERATOR KOMPARASI (OPERATOR PERBANDINGAN), DAN CONDITIONAL STATEMENT (IF, ELSE, DAN ELIF)\n")

            # Percobaan
print("			====== PERCOBAAN ======")

    # Program 4.1 Operasi Logika atau Boolean
print("\n	# Program 4.1 Operasi Logika atau Boolean")

# NOT (akan bernilai kebalikannya)
print('\n====== NOT ======')
a = False
b = not a
print('NOT', a, '=', b)

# OR (akan bernilai True jika salah satunya True)
print('\n====== OR ======')
a = True
b = False
c = a or b
print(a, 'OR', b, '=', c)
a = False
b = False
c = a or b
print(a, 'OR', b, '=', c)

# AND (akan bernilai True jika keduanya True)
print('\n====== AND ======')
a = True
b = False
c = a and b
print(a, 'AND', b, '=', c)
a = False
b = False
c = a and b
print(a, 'AND', b, '=', c)

# XOR (akan bernilai True jika salah satunya bernilai berbeda [salah satunya True, sisanya False])
print('\n====== XOR ======')
a = True
b = False
c = a ^ b
print(a, 'XOR', b, '=', c)
a = False
b = False
c = a ^ b
print(a, 'XOR', b, '=', c)

    # Program 4.2 Operasi Logika atau Boolean dan Komparasi
print("\n	# Program 4.2 Operasi Logika atau Boolean dan Komparasi\n")

# +++ 3 --- 10 +++ 
# nilai < 3 atau nilai > 10

input_user = float(input("Masukkan angka yang bernilai\nkurang dari 3\natau\nlebih besar dari 10\n: "))

# Memeriksa apakah angka kurang dari 3
kurang_dari_3 = input_user < 3
print("Kurang dari 3 = ", kurang_dari_3)

# Memeriksa apakah angka lebih dari 10
lebih_dari_10 = input_user > 10
print("Lebih dari 10 = ", lebih_dari_10)

syarat = kurang_dari_3 or lebih_dari_10
print("Angka yang Anda masukkan: ", syarat)

# --- 3 +++ 10 ---
# 3 < nilai < 10

input_user = float(input("\nMasukkan angka yang bernilai\nlebih dari 3\ndan\nkurang dari 10\n: "))

# Memeriksa apakah angka kurang dari 3
lebih_dari_3 = input_user > 3
print("Lebih dari 3 = ", lebih_dari_3)

# Memeriksa apakah angka kurang dari 10
kurang_dari_10 = input_user < 10
print("Kurang dari 10 = ", kurang_dari_10)

syarat = lebih_dari_3 and kurang_dari_10
print("Angka yang Anda masukkan: ", syarat)

    # Program 4.3 IF dan ELSE
print("\n	# Program 4.3 IF dan ELSE\n")

nama = input("Siapa nama Anda? ")
# if inline
if nama == "Jokowi" : print("Hidup Jokowi!")
# if indentation
if nama == "Soekarno" :
	print("Hidup karbit!")
	print("Hidup my bini!")
# else statement
if nama == "Gibran" :
	print("Aku tahu nama bapakmu!")
else :
		print("Aku tak tahu nama bapakmu.")

	# Program 4.4 ELSE IF (ELIF) Statement
print("\n	# Program 4.4 ELSE IF (ELIF) Statement\n")

nama = input("Tulislah nama seseorang! ")

if nama == "Soekarno" :
	print("K A R B I D A")
elif nama == "Soeharto" :
	print("D W I F U N G S I")
elif nama == "Habibie" :
	print("R U P I A H")
elif nama == "Gus Dur" :
	print("P L U R A L")
elif nama == "Jokowi" :
	print("P E N G H O E T A N K")
else :
	print("Hmmm... I don't know what to say.")

		# Latihan
print("\n			====== LATIHAN ======\n")

# Buatlah program yang meminta user memasukkan usia seseorang, lalu kategorikan usia tersebut berdasarkan kriteria berikut:
# 0 - 12 tahun: Anak-anak
# 13 - 17 tahun: Remaja
# 18 - 59 tahun: Dewasa
# 60 tahun ke atas: Lansia

usia = float(input("Masukkan usia: "))
if 0 <= usia <= 12 :
	print("Kategori usia: Anak-anak")
elif 13 <= usia <= 17 :
	print("Kategori usia: Remaja")
elif 18 <= usia <= 59 :
	print("Kategori usia: Dewasa")
elif usia >= 60 :
	print("Kategori usia: Lansia")
else :
	print("Harap masukkan usia yang benar!")