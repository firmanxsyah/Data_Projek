def data_input_pertama():
    while True:
        try:
            harga = int(input('MASUKKAN HARGA : '))
            return harga
        except ValueError:
            print('HARGA TIDAK VALID, HARUS ANGKA.')

def diskon_input():
    harga_awal = data_input_pertama()

    # Input diskon pertama
    while True:
        try:
            data_diskon = float(input('MASUKKAN DISKON PERTAMA (%): '))
            if data_diskon > 100 or data_diskon < 0:
                print('DISKON HARUS ANTARA 0 - 100')
                continue
            break
        except ValueError:
            print('DISKON HARUS ANGKA')

    # Hitung harga setelah diskon pertama
    faktor_diskon = 1 - (data_diskon / 100)
    harga_terkini = harga_awal * faktor_diskon

    # Mulai masukkan diskon tambahan berulang kali
    while True:
        data = input("MASUKKAN DISKON SELANJUTNYA (%) atau '=' untuk mengakhiri: ")

        if data == '=':
            break

        try:
            diskon_tambahan = float(data)
            if diskon_tambahan > 100 or diskon_tambahan < 0:
                print("DISKON HARUS ANTARA 0 - 100")
                continue
        except ValueError:
            print('DISKON HARUS ANGKA atau "=" untuk berhenti')
            continue

        # Hitung diskon bertingkat
        harga_terkini *= (1 - diskon_tambahan / 100)

    total_diskon_rupiah = harga_awal - harga_terkini
    total_diskon_persen = (1 - (harga_terkini / harga_awal)) * 100

    print('\n=== RINGKASAN ===')
    print(f'Harga awal         : Rp {harga_awal:,.2f}')
    print(f'Harga akhir        : Rp {harga_terkini:,.2f}')
    print(f'Potongan total     : Rp {total_diskon_rupiah:,.2f}')
    print(f'Total diskon (%)   : {total_diskon_persen:.2f}%')

diskon_input()
