# BAGIAN 5: PERULANGAN (LOOPING [FOR DAN WHILE]), DAN KONTROL PERULANGAN (LOOP CONTROL [CONTINUE, PASS, DAN BREAK])
print("# BAGIAN 5: PERULANGAN (LOOPING [FOR DAN WHILE]), DAN KONTROL PERULANGAN (LOOP CONTROL [CONTINUE, PASS, DAN BREAK])\n")

			# Percobaan
print("			====== PERCOBAAN ======")

	# Program 5.1 For Loop
print("\n	# Program 5.1 For Loop")

# Perulangan (Loop)
print("\nPerulangan (Loop)")

angka = 1
print(angka)
angka = angka + 1
print(angka)
angka = angka + 1
print(angka)

# Perulangan (Loop) dengan List
print("\nPerulangan (Loop) dengan List")

data_list = [0,1,2,3,4] # ini adalah list
print("data = ", data_list)

for x in data_list :
    print(f"x sekarang → {x}") # print(f) -> kombinasi text dan variabel

# Perulangan (Loop) dengan Range
print("\nPerulangan (Loop) dengan Range")

data_range = range(0,4)
print("data = ", data_range)

for y in data_range :
    print(f"y sekarang → {y}")

# Perulangan (Loop) ketika Menggunakan String
print("\nPerulangan (Loop) ketika Menggunakan String")

data_str = "Hidup mahasiswa!"

for huruf in data_str :
    print(huruf)

	# Program 5.2 While Loop
print("\n	# Program 5.2 While Loop\n")

angka = 0
print(f"angka sekarang (inisialisasi) → {angka}")

while angka < 5 :
    angka += 1 # angka = angka + 1
    print(f"angka sekarang → {angka}")
    print("Jokowi 3 periode!")
print("Loop sudah berhenti.")

	# Program 5.3 Kontrol Perulangan: Continue dan Pass
print("\n	# Program 5.3 Kontrol Perulangan: Continue dan Pass")

# pass → dia berfungsi sebagai DUMMY, tidak akan dieksekusi
print("\n====== PASS ======\n")

print("Jika tidak ada aksi khusus saat angka bernilai 3 (pass):")

angka = 0

while angka < 5 :
    angka = angka + 1
    if angka == 3 :
        pass # belum ada aksi khusus saat angka bernilai 3, ini tidak akan dieksekusi
    print(f"angka sekarang → {angka}")

print("\nJika ada aksi khusus saat angka bernilai 3, misalnya:")

angka = 0
print(f"angka sekarang (inisialisasi) → {angka}")

while angka < 5 :
    angka = angka + 1
    if angka == 3 :
        print("[Sebelumnya, ini adalah pass] Three, here we go...")
    print(f"angka sekarang → {angka}")

# continue
print("\n====== CONTINUE ======\n")

# Contoh 1
print("Contoh Continue 1")

for i in range(5) :
	if i == 2 :
	   continue  # saat i bernilai 2, sisa kode di bawah [pada kasus ini: kode print] akan dilewati
	print(i)

# Contoh 2
print("\nContoh Continue 2")

angka = 0
print(f"angka sekarang (inisialisasi) → {angka}")

while angka < 5 :
    angka = angka + 1
    if angka == 3 :
    	continue # ketika angka bernilai 3, kode apa pun di bawah continue dalam blok loop [pada kasus ini: kode print dalam blok while loop] akan dilewati (tidak dieksekusi) untuk putaran tersebut
    print(f"angka sekarang → {angka}")

	# Program 5.4 Kontrol Perulangan: Break
print("\n	# Program 5.4 Kontrol Perulangan: Break")

# break
print("\n====== BREAK ======\n")

angka = 0
print(f"angka sekarang (inisialisasi) → {angka}")

while angka < 5 :
    angka = angka + 1
    if angka == 3 :
    	break # ketika angka bernilai 3, perulangan akan dihentikan secara paksa, sehingga program akan keluar dari blok loop tersebut [pada kasus ini: blok while loop] sebelum waktunya
    print(f"angka sekarang → {angka}")
print("Loop sudah berhenti.")
   
	# Program 5.5 Latihan Membuat Segitiga Menggunakan Loop
print("\n	# Program 5.5 Latihan Membuat Segitiga Menggunakan Loop\n")

# 1. Menggunakan For Loop
print("[Contoh 1] Menggunakan For Loop")

tinggi = 9 # saat dijadikan range, angka 9 adalah batas akhir (stop) sehingga dimulai dari 0 dan output terakhirnya 8
panjang_pucuk = 1

for t in range(tinggi) :
	print(f"↑ Tinggi = {t}\n↓ Panjang = {panjang_pucuk}") # tinggi segitiga diukur dari atas
	print("•" * panjang_pucuk)
	panjang_pucuk += 1
	
print("\n[Contoh 2] Menggunakan For Loop (Penyempurnaan)")

tinggi = 9 # saat dijadikan range, angka 9 adalah batas akhir (stop) sehingga dimulai dari 0 dan output terakhirnya 8
panjang_pucuk = 1

for t in range(tinggi) :
	print(f"↑ Tinggi = {t}") # tinggi segitiga diukur dari atas
	print("•" * panjang_pucuk)
	print("↑ Panjang = ", panjang_pucuk) # panjang segitiga saat tinggi tertentu
	panjang_pucuk += 1 # panjang terakhirnya adalah 9 karena nilai panjang ditambahkan 1 di akhir loop. Tinggi = 9 tidak keluar di output karena loop sudah tidak berlaku ketika tinggi = 9
	
print("\nSegitiga:")
	
tinggi = 9 # saat dijadikan range, angka 9 adalah batas akhir (stop) sehingga dimulai dari 0 dan output terakhirnya 8
panjang_pucuk = 1

for t in range(tinggi) :
	print("•" * panjang_pucuk)
	panjang_pucuk += 1 # panjang terakhirnya adalah 9 karena nilai panjang ditambahkan 1 di akhir loop. Tinggi = 9 tidak keluar di output karena loop sudah tidak berlaku ketika tinggi = 9
	
# 2. Menggunakan While Loop
print("\nMenggunakan While Loop")

tinggi = 8
panjang_pucuk = 1

while True : # infinite loop, memerlukan break untuk menghentikanya. Tidak ada hal yang dicek atau dievaluasi karena nilai True yang dituliskan di situ sudah berupa nilai boolean tetap (konstan) yang secara mutlak selalu bernilai benar
    print(f"↓ Panjang = {panjang_pucuk}")
    print("•" * panjang_pucuk)
    panjang_pucuk += 1
    if panjang_pucuk > tinggi :
    	print(f"Nilai panjang sekarang = {panjang_pucuk}\nNilai tinggi sekarang = {tinggi}\n{panjang_pucuk} > {tinggi}\nBreak akan segera dijalankan.")
    	break
   
print("\nSegitiga (Infinite White Loop):")
tinggi = 8
panjang_pucuk = 1

while True : # infinite loop, memerlukan break untuk menghentikanya. Tidak ada hal yang dicek atau dievaluasi karena nilai True yang dituliskan di situ sudah berupa nilai boolean tetap (konstan) yang secara mutlak selalu bernilai benar
    print("•" * panjang_pucuk)
    panjang_pucuk += 1
    if panjang_pucuk > tinggi :
    	print(f"Nilai panjang sekarang = {panjang_pucuk}\nNilai tinggi sekarang = {tinggi}\n{panjang_pucuk} > {tinggi}\nBreak dijalankan.")
    	break

			# Latihan
print("\n			====== Latihan ======\n")

# 1. Buat program yang menampilkan bilangan ganjil dan genap dari 1 sampai 50 menggunakan perulangan!
print("====== Program untuk Menampilkan Semua Bilangan Ganjil dan Genap dari 1 sampai 50 Menggunakan Perulangan ======\n")

bilangan = range(51)

print(bilangan, "akan dicek")
for b in bilangan :
	print(f"angka {b} akan dicek")
print("↑ Di atas adalah seluruh nilai dari", bilangan, "\n")

for x in bilangan :
    if x % 2 != 0 :
    	print(f"angka {x} ganjil")
    else :
    	print(f"angka {x} genap")

# 2.  Buat program yang menampilkan semua bilangan prima antara 1 sampai 100 menggunakan perulangan!
print("\n====== Program untuk Menampilkan Semua Bilangan Prima dari 1 sampai 100 Menggunakan Perulangan ======\n")

bilangan = range(101)

print(bilangan, "akan dicek")
for b in bilangan :
	print(f"angka {b} akan dicek")
print("↑ Di atas adalah seluruh nilai dari", bilangan, "\n")

for x in bilangan :
    if x == 0 or x == 1 :
    	continue
    jumlah_pembagi = 0
    for pembagi in bilangan :
    	if pembagi == 0 :
    		continue
    	if x % pembagi == 0 :
    		jumlah_pembagi += 1
    if jumlah_pembagi == 2 :
    	print(f"angka {x} prima")
