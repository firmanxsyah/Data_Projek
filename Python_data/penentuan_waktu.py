# Fungsi untuk menentukan AM atau PM
def waktu_am_pm(x): 
    if x < 12:
        return 'AM'  # Jam 0–11 dianggap AM
    else:
        return 'PM'  # Jam 12–23 dianggap PM
    

# Fungsi utama untuk menentukan waktu salam dan format jam 12 jam
def pembagian_waktu(x):

    # Validasi input: jika di luar rentang 1–24
    if x < 1 or x > 24:
        print('tidak termasuk dalam angka % waktu, pilih opsi (0-24)')
        return  # keluar dari fungsi jika input tidak valid

    # Menentukan AM atau PM
    waktu = waktu_am_pm(x)

    # Menentukan waktu salam (pagi, siang, sore, malam)
    if x == 0 or x == 24:
        waktu_hari = 'pagi'
    elif x >= 1 and x < 10:
        waktu_hari = 'pagi'
    elif x >= 10 and x < 15:
        waktu_hari  = 'siang'
    elif x >= 15 and x < 18:
        waktu_hari = 'sore'
    else:
        waktu_hari = 'malam'
    
    # Konversi jam 24-jam ke format 12-jam
    if x == 0 or x == 24:
        bilangan12 =  12
    elif x <= 12:
        bilangan12 = x
    else:
        bilangan12 = x - 12

    # Menampilkan hasil akhir
    print(f'Jam {x} adalah jam {bilangan12} {waktu} untuk selamat {waktu_hari}')


# Input dari pengguna
data_input = int(input('MASUKAN ANGKA UNTUK MENENTUKAN SALAM & WAKTU (OPSI 0-24):'))

# Memanggil fungsi
pembagian_waktu(data_input)
