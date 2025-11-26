# Kelompok 1
# Kalkulator sederhana 

# Fungsi untuk operasi Penambahan
def tambah(x, y):
    return x + y

# Fungsi untuk operasi Pengurangan
def kurang(x, y):
    return x - y

# Fungsi untuk operasi Perkalian
def kali(x, y):
    return x * y

# Fungsi untuk operasi Pembagian
def bagi(x, y):
    # Cek untuk menghindari pembagian dengan nol
    if y == 0:
        return "Error, Pembagian dengan nol tidak boleh."
    return x / y

def kalkulator():
    print("Selamat datang di Kalkulator Sederhana")
    print("Pilih operasi:")
    print("1. Tambah (+)")
    print("2. Kurang (-)")
    print("3. Kali (*)")
    print("4. Bagi (/)")

    while True:
        # Minta input dari pengguna
        pilihan = input("Masukkan pilihan (1/2/3/4): ")

        # Cek apakah pilihan valid
        if pilihan in ('1', '2', '3', '4'):
            try:
                # Minta input angka
                angka1 = float(input("Masukkan angka pertama: "))
                angka2 = float(input("Masukkan angka kedua: "))
            except ValueError:
                print("Masukkan angka yang sudah ada sesuai keterangan yang sudah ada.")
                continue

            if pilihan == '1':
                print(f"{angka1} + {angka2} = {tambah(angka1, angka2)}")

            elif pilihan == '2':
                print(f"{angka1} - {angka2} = {kurang(angka1, angka2)}")

            elif pilihan == '3':
                print(f"{angka1} * {angka2} = {kali(angka1, angka2)}")

            elif pilihan == '4':
                hasil_bagi = bagi(angka1, angka2)
                # Tampilkan pesan error jika terjadi pembagian nol
                if isinstance(hasil_bagi, str):
                    print(hasil_bagi)
                else:
                    print(f"{angka1} / {angka2} = {hasil_bagi}")
            
            # Tanyakan apakah pengguna ingin melakukan perhitungan lagi
            ulang = input("Ingin menghitung lagi? (ya/tidak):")
            if ulang.lower() != 'ya':
                print("Terima kasih! Sampai jumpa.")
                break

        else:
            print("Masukan pilihan yang tersedia.")

# Jalankan kalkulator
kalkulator()
