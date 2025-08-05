import datetime as dt
import pandas as pd 
import numpy as np
# Baca dataset https://storage.googleapis.com/dqlab-dataset/retail_raw_reduced.csv
url = 'https://drive.usercontent.google.com/download?id=1CHv55yVL8HtpiMx2mVSyZ8TWWO2tdO_y&export=download&authuser=0&confirm=t&uuid=545d8cf2-c67a-422b-b906-8a80df1c2bef&at=AN8xHooIzTELtUP7lG6vyhRCow02:1753531400294'

#membaca file csv dari data "online"
dataset = pd.read_csv(url)

#cek terlebih dahulu kolom yang tersedia
print(f'jumlah kolom yang tersedia dalama data dataset : \n{dataset.columns}\n')

# kolom yang tersedia ['donor_id', 'age_group', 'gender', 'name', 'email', 'country','donation_type', 'donation_amount', 'donation_date', 'payment_method','newsletter_opt_in', 'referral_channel', 'sector', 'campaign']"

#cek jumlah baris dan kolom (10000,14)
print(f'jumlah nilai baris dan kolom : {dataset.shape} \n') 

#cek apakah ada data yang kosong di setiap sel baris
print(f'cek nilai kosong dari kolom/baris kosong : \n{dataset.isnull().sum()} \n')

#cek total jumlah unique disetiap nama digunakan sebagai id// kolom donor_id tidak dapat digunakan sebagai id pengguna karaene hanya mencatat id transaksi donasi
total_data_unik = dataset['name'].nunique()
print(f'jumlah nama data_unik :{total_data_unik}\n')

#cek data_duplikat disetiap kolom
total_data_duplikat = dataset['name'].duplicated().sum()
print(f'jumlah nama data_duplikat :{total_data_duplikat}')

#mengubah nama kolom sesuai dengan yang dibutuhkan agar mudah terbaca
dataset.rename(columns={ 'donation_date': 'tanggal_donasi',
                                 'payment_method': 'metode_pembayaran',
                                 'country':'negara',
                                 'gender':"jenis_kelamin",
                                 "sector":"sektor",
                                 "campaign":'kampanye',
                                 "name":"nama",
                                 'age_group':'umur',
                                 'donation_type':'tipe_donasi',
                                 'referral_channel':'saluran_rujukan',
                                 'donation_amount':'uang_donasi'

                            
}, inplace=True
)

#untuk mensortir dataset assending berdasarkan nama
dataset['nama']  = sorted(dataset['nama'])
dataset['nama']  = dataset['nama'].str.lower()

#dikarenakan age_group berupa rentan umur kita ubah terlebih dahulu ke dalam bilangan real
def data_usia(x):
    if isinstance(x, str) and "-" in x: #isntance digunakan apakah x itu termasuk string dan tanda 'and' memastikan x memiliki "-" untuk bernilai True
        data = x.split("-") # memisahkan ke dalam list contoh hasil dari 50-60 adalah [50, 60]
        usia = (int(data[0]) + int(data[1]))/2 #melakukan agg pada data 
        return round(usia) #round digunakan untuk membulatkan bilangan terdekat
    else:
        try:
            return x #jika data tidak termasuk dalam operasi if maka akan di langunsung dimasukan dalam if
        except ValueError:
            return np.nan #semisalkan dalam bentuk kalimat akan bernilai null

#melakukan perubahan nilai pada 'umur dengan menganti range menjadi bilangan bulan
dataset['umur'] = dataset['umur'].apply(lambda x: data_usia(x))

#cek data nama yang sama yang diseuaikan dengan kolom usia
data_group = dataset[dataset.duplicated(subset=['nama'], keep=False)]
print(data_group.head(10))

#menganti umur dengan nilai max dari nama yang sama
umur_fix = (dataset.drop_duplicates(subset='nama')[['nama', 'umur']].set_index('nama')['umur'])

# Ganti semua nilai umur berdasarkan umur pertama per nama
dataset['umur'] = dataset['nama'].map(umur_fix)

#cek kembali kesesuaian data.
data_group = dataset[dataset.duplicated(subset=['nama'], keep=False)]
print(f'perbaikan data usia {data_group.head(10)}')


#merubah data jenis_kelamin female % male agar tidak sama nilainya sesuai nama
jenis_kelamin_fix = (dataset.drop_duplicates(subset='nama')[['nama', 'jenis_kelamin']].set_index('nama')['jenis_kelamin'])
dataset['jenis_kelamin'] = dataset['nama'].map(jenis_kelamin_fix)

#cek data nama yang sama yang diseuaikan dengan kolom kenis_kelamin
data_group = dataset[dataset.duplicated(subset=['nama'], keep=False)]
print(f'perbaikan data jenis_kelamin {data_group.head(10)}')

#print dataset kembali pastikan kolom tidak ada yang bertambah dan lebih
print(dataset.tail(10))

#merubah value negara sesuai dengan nama
negara_fix = (dataset.drop_duplicates(subset='nama')[['nama', 'negara']].set_index('nama')['negara'])
dataset['negara'] = dataset['nama'].map(negara_fix)


# Asumsi Data:
# Setiap entri (baris) dalam DataFrame diasumsikan memiliki 'Nama', 'negara dan 'Usia' yang unik.
# Ini berarti tidak ada dua orang dengan nama dan usia yang sama persis.
# Namun, perlu dicatat bahwa 'Nama' saja mungkin tidak unik jika ada dua orang berbeda dengan nama yang sama.
# Kombinasi 'Nama' dan 'Usia' lebih cenderung menjamin keunikan identitas.

# Untuk kolom lainnya, seperti 'Sektor' atau 'Pekerjaan':
# Diasumsikan bahwa satu individu (nama dan usia unik) dapat memiliki lebih dari satu pekerjaan atau terlibat dalam lebih dari satu sektor.
# Oleh karena itu, data mungkin mencatat beberapa entri untuk satu orang jika mereka memiliki peran ganda,
# atau kolom 'Sektor' itu sendiri dapat berisi nilai gabungan (misalnya, list atau string yang dipisahkan koma)
# untuk merepresentasikan beragam pekerjaan/sektor mereka.

#membuat pengelompokan usia dari kolom umur
def rentan_usia(x):
    if x <= 19: #jika x sudah terpenuhi maka akan memblok semua baris di bawah
        return 'Remaja'
    if x <= 30:
        return 'Dewasa Awal'
    if x <= 50:
        return 'Dewasa Madya'
    if x <= 61:
        return 'lansia Awal'
    return 'lansia'

#penerapan fungsi ke dalam kolom baru 'kelompok usia'
dataset['kelompok usia'] = dataset['umur'].apply(lambda x: rentan_usia(x))
print(dataset.head(10))

#membuat fungsi untuk mengkonversi euro ke rupiah
def kovensi_rupiah(x):
    try:
        rupiah = int(x)
        return rupiah * 19000
    except ValueError:
        return np.nan #no nan digunakan untuk mising value misalakan 1+nan+1 jika mengambil mean maka 1+1/2 bukan 1+1+0/3

#masukan fungsi ke dalam kolom agar bisa merubah value
dataset['uang_donasi'] = dataset['uang_donasi'].apply(lambda x : kovensi_rupiah(x))
print(dataset['uang_donasi'].head(10)) 



print
#melakukan filtering data untuk menampilkan data awal2024 akhir2024 
dataset['tanggal_donasi'] = pd.to_datetime(dataset['tanggal_donasi'])
dataset = dataset[
    (dataset['tanggal_donasi'] >= '2024-01-01') &
    (dataset['tanggal_donasi'] <= '2024-12-31')
]

#membuat kolom baru untuk menentukan quartile 
dataset['quartil_2024'] = dataset['tanggal_donasi'].dt.to_period('Q').astype(str)
print(dataset['quartil_2024'].head(10))

# Konversi gender
def data_gender(x):
    x = str(x).lower()
    if x == 'male':
        return 'Pria'
    elif x == 'female':
        return 'Wanita'
    else:
        return 'Lainnya'
    
dataset['jenis_kelamin'] = dataset['jenis_kelamin'].apply(lambda x: data_gender(x))

print(dataset)
#ekport data ke dalam csv
dataset.to_csv('D:/STUDY/dataset_animal_0.csv', index=False) #---> hapus # sesuaikan lokasi penyimpanan


group = dataset['nama'].nunique()
print(group)