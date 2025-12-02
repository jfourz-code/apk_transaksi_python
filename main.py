import datetime
from class_item import *
from apk_db import *
import time


garis = "=" * 30
garis_panjang = "=" * 70
tanggal = datetime.date.today().strftime("%Y-%m-%d")
waktu_lengkap = datetime.datetime.now()
jam = waktu_lengkap.strftime("%H:%M:%S")


def buat_akun_baru():
    print(f"\n{garis} 💳 BUAT AKUN BARU 💳 {garis}")
    
    try:
        nama_akun = input("\n💳 Masukkan Nama Akun: ")
        password = input("🔒 Masukkan password: ")
        saldo = int(input("💰 Masukkan jumlah saldo: Rp."))
        while saldo < 0:
            print("⚠️ Saldo tidak bisa 0 ataupun minus!")
            saldo = int(input("💰 Masukkan jumlah saldo: Rp. "))
            
        tanggal_pengisian = tanggal
        
        akun_baru = Akun(
            id_akun=None,
            nama_akun=nama_akun,
            password=password,
            saldo=saldo,
            tanggal_pengisian=tanggal_pengisian
        )
        
        if buat_akun(akun_baru):
            print("\n✅ Berhasil Membuat Akun")
            menu_paling_utama()
        else:
            print("\n❌ Gagal membuat akun")
            menu_paling_utama()
            
    except Exception as e:
        print(f"\nℹ️ Error saat membuat akun: {e}")


def lihat_semua_data_akun_tanpa_judul():
    data_akun = lihat_data_akun()
    
    if not data_akun:
        print("\nℹ️ Tidak ada list akun!")
        return
    
    for obj in data_akun:
        obj.tampilkan_info_akun()


def lihat_semua_data_akun():
    
    print(f"\n{garis} 📜 LIHAT DATA AKUN 📜 {garis}")
    
    data_akun = lihat_data_akun()
    
    if not data_akun:
        print("\nℹ️ Tidak ada list akun!")
        return
    
    for obj in data_akun:
        obj.tampilkan_info_akun()


def update_data_akun():
    
    print(f"\n{garis} ✏️  UPDATE DATA AKUN ✏️  {garis}")
    
    lihat_semua_data_akun_tanpa_judul()
    
    try:
        id_target = int(input("\n💳 Masukkan ID Akun: "))
        nama_akun = input("💳 Masukkan Nama Akun Terbaru: ")
        password = input("🔑 Masukkan Password Terbaru: ")
        
        
        tanggal_baru = tanggal
        
        if update_akun(id_target, nama_akun, password,tanggal_baru):
            print(f"\n✅ ID Akun {id_target} berhasil di update")
        else:
            print(f"\n❌ ID Akun {id_target} gagal di update")
            
    except ValueError:
        print("\nℹ️ Inputan harus berupa angka (ID)")
    except Exception as e:
        print(f"\n⚠️ Error saat update: {e}")



def hapus_data_akun():
    
    print(f"\n{garis} 🗑️ HAPUS DATA AKUN 🗑️ {garis}")
    
    lihat_semua_data_akun_tanpa_judul()
    
    try:
        id_target = int(input("\n💳 Masukkan ID Akun: "))
        password = input("🔑 Masukkan Password Akun: ")
        konfimasi = input(f"ℹ️  Apakah anda yakin ingin menghapus ID Akun: {id_target}? (y/n): ").lower()
        if konfimasi == "y":
            if delete_akun(id_target, password):
                print(f"\n✅ Berhasil menghapus data ID Akun : {id_target}")
            else:
                print(f"\n❌ Gagal menghapus ID Akun: {id_target}")
        else:
            print("\n❌ Penghapusan dibatalkan")
    except ValueError:
        print(f"\nℹ️ Inputan harus berupa angka (ID)")
    except Exception as e:
        print(f"\n⚠️ Error saat menghapus akun: {e}")



def menu_akun():
    print(f"\n{garis_panjang}{"=" * 7}")
    print(f"{garis} 💳 MENU AKUN 💳 {garis}")
    print(f"{garis_panjang}{"=" * 7}")
    
    create_table_akun()
    
    while True:
        print("\n1.📜 Lihat Data Akun")
        print("2.✏️  Update Data Akun")
        print("3.🗑️  Hapus Data Akun")
        print("4.🚪 Keluar")
        pilih = int(input("➡️  Masukkan pilihan: "))
        if pilih == 1:
            lihat_semua_data_akun()
        elif pilih == 2:
            update_data_akun()
        elif pilih == 3:
            hapus_data_akun()
        elif pilih == 4:
            menu_utama_awal()
        else:
            print("⚠️ Inputan salah!")
            


##########################################################################################



def buat_transaksi_baru():
    total_saldo = jaga_kecurangan_saldo()
    
    print(f"\n{garis} 💸 BER - TRANSAKSI 💸 {garis}")
    
    try:
        nama_akun = (input("\n💳 Masukkan Nama Akun: "))
        password = input("🔑 Masukkan Password Akun: ")
        status = autentikasi_akun_lewat_nama(nama_akun, password)
        while not status:
            print("⚠️  Nama Akun atau Password")
            break
        else:
            tipe = input("⇆ Tipe (➕ Masuk/➖ Keluar): ").lower()
            if tipe == "masuk" and status:
                jumlah = int(input("💰 Masukkan jumlah uang: Rp."))
                while jumlah < 0:
                    print("⚠️  Uang yang diinput tidak boleh minus!")
                    jumlah = int(input("ℹ️💰 Mohon masukkan ulang: Rp."))
                        
                kategori = "Transfer"
                deskripsi = input("✍️  Masukkan deskripsi transaski: ")
                akun_sumber = input("💳  Masukkan Akun Sumber: ")
                akun_tujuan = nama_akun
                        
            elif tipe == "keluar" and status:
                jumlah = int(input("💰 Masukkan jumlah uang: Rp."))
                while jumlah < 0:
                    print("⚠️  Uang yang diinput tidak boleh minus!")
                    jumlah = int(input("ℹ️ 💰 Mohon masukkan ulang: Rp."))
                    
                saldo_saat_ini = total_saldo.get(nama_akun, 0)
                while jumlah > saldo_saat_ini:
                    print("⚠️  Saldo tidak cukup!")
                    jumlah = int(input("ℹ️💰 Mohon masukkan ulang: Rp."))
                        
                kategori = input("🏷️  Masukkan kategori (Belanja/DLL): ")
                deskripsi = input("✍️  Masukkan deskripsi transaski: ")
                akun_sumber = nama_akun
                akun_tujuan = input("➡️  Masukkan akun tujuan: ")
            else:
                print("⚠️  Inputan tidak valid!")
                

                
            tanggal = datetime.date.today().strftime("%Y-%m-%d")
            tanggal = tanggal
                
            waktu_lengkap = datetime.datetime.now()
            jam = waktu_lengkap.strftime("%H:%M:%S")
            jam = jam
                

            transaksi_baru = CatatanTransaksi(
                id_transaksi=None,
                jumlah=jumlah,
                tipe=tipe,
                kategori=kategori,
                deskripsi=deskripsi,
                akun_sumber=akun_sumber,
                akun_tujuan=akun_tujuan,
                tanggal=tanggal,
                jam_transaksi=jam
            )

            if buat_transaksi(transaksi_baru):
                print("\n✅ Berhasil bertransaksi & mencatat transaksi")
            else:
                print("\n❌  Gagal bertransaksi & mencatatat transaksi")
            

                
    except Exception as e:
        print(f"\n⚠️ ❌  Error saat bertransaksi: {e}")



def lihat_catatan_transaksi_tanpa_judul():
    data_transaksi = lihat_semua_transaksi()
    
    if not data_transaksi:
        print("ℹ️ Tidak ada transaksi tercatata")
        return

    for obj in data_transaksi:
        obj.tampilkan_info_transaksi()



def lihat_transaksi():
    print(f"\n{garis} 📜 LIHAT CATATAN TRANSAKSI 📜 {garis}")
    
    data_transaksi = lihat_semua_transaksi()
    
    if not data_transaksi:
        print("ℹ️ Tidak ada transaksi tercatata")
        return

    for obj in data_transaksi:
        obj.tampilkan_info_transaksi()



def update_catatan_transaksi():
    print(f"\n{garis} ✏️ UPDATE CATATAN TRANSAKSI ✏️ {garis}")
    
    lihat_catatan_transaksi_tanpa_judul()
    
    try:
        id_transaksi = int(input("\n📜 Masukkan ID Transaksi: "))
        
        kategori = input("🏷️ Masukkan kategori Terbaru: ")

        deskripsi = input("✍️ Masukkan deksripsi yang terbaru: ")
        
        if update_transaksi(id_transaksi, kategori, deskripsi):
            print(f"✅ Berhasil meng-update catatan transaksi ID {id_transaksi}")
        else:
            print(f"❌ Gagal meng-update ID {id_transaksi}")
            
    except ValueError:
        print("\n⚠️ Input harus berupa angka (ID)")
    except Exception as e:
        print(f"\n⚠️❌ Error saat meng-update: {e}")




def hapus_catatan():
    print(f"\n{garis} 🗑️ HAPUS CATATAN 🗑️ {garis}")
    
    lihat_catatan_transaksi_tanpa_judul()
    
    try:
        id_transaksi = int(input("\n📜 Masukkan ID Transaksi: "))

        konfimasi = input(f"ℹ️ Apakah anda yakin ingin menghapus ID Transaksi: {id_transaksi}? (y/n): ").lower()
        if konfimasi == "y":
            if hapus_data_transaksi(id_transaksi):
                print(f"\n✅ Berhasil menghapus catatan ID {id_transaksi}")
            else:
                print(f"\n❌ Gagal menghapus catatan ID {id_transaksi}")
        else:
            print("\n❌ Penghapusan dibatalkan")
    except ValueError:
        print("\n⚠️ Inputan harus berupa angka (ID)")
    except Exception as e:
        print(f"\n⚠️❌ Error saat menghapus: {e}")


def jaga_kecurangan_saldo():
    list_akun = lihat_data_akun()
    list_transaksi = lihat_semua_transaksi()
    saldo_saat_ini = {}
    
    for akun in list_akun:
        saldo_saat_ini[akun.nama_akun] = akun.saldo

        
    for transaksi in list_transaksi:
        jumlah = transaksi.jumlah
        tipe = transaksi.tipe.lower()
        akun_sumber = transaksi.akun_sumber
        akun_tujuan = transaksi.akun_tujuan
        
        if akun_sumber not in saldo_saat_ini:
            print(f"   [WARNING] Transaksi ID {transaksi.id_transaksi} GAGAL. Akun Sumber '{akun_sumber}' tidak ditemukan.")
            continue
        
        if tipe == "keluar":
            saldo_saat_ini[akun_sumber] -= jumlah
            
            saldo_saat_ini[akun_tujuan] += jumlah
            
        if tipe == "masuk":
            saldo_saat_ini[akun_sumber] += jumlah
            
            saldo_saat_ini[akun_tujuan] += jumlah

    return saldo_saat_ini



def hitung_saldo_sisa():
    list_akun = lihat_data_akun()
    list_transaksi = lihat_semua_transaksi()
    saldo_saat_ini = {}
    
    for akun in list_akun:
        saldo_saat_ini[akun.nama_akun] = akun.saldo


        
    for transaksi in list_transaksi:
        jumlah = transaksi.jumlah
        tipe = transaksi.tipe.lower()
        akun_sumber = transaksi.akun_sumber
        akun_tujuan = transaksi.akun_tujuan
        
        if akun_sumber not in saldo_saat_ini:
            print(f"   [WARNING] Transaksi ID {transaksi.id_transaksi} GAGAL. Akun Sumber '{akun_sumber}' tidak ditemukan.")
            continue
        
        if tipe == "keluar":
            saldo_saat_ini[akun_sumber] -= jumlah
            
            saldo_saat_ini[akun_tujuan] += jumlah
            
        if tipe == "masuk":
            saldo_saat_ini[akun_sumber] -= jumlah
            
            saldo_saat_ini[akun_tujuan] += jumlah
            
    for nama, saldo_akhir in saldo_saat_ini.items():
        print(f"👋😊 Hai, {nama}")
        print(f"💰 Saldo Sekarang: Rp.{saldo_akhir:,}")
        return 



def menu_transaksi():
    print(f"\n{garis_panjang}")
    print(f"{garis} 💸 MENU TRANSAKSI 💸 {garis}")
    print(f"{garis_panjang}")
    
    create_table_catatan()
    
    while True:
        print("\n1.💸 Transaksi")
        print("2.📜 Lihat Catatan Transaksi")
        print("3.✏️  Update Catatan Transaksi")
        print("4.🗑️  Hapus Catatan Transaksi")
        print("5.🚪 Keluar")
        pilih = int(input("➡️  Masukkan pilihan: "))
        if pilih == 1:
            buat_transaksi_baru()
        elif pilih == 2:
            lihat_transaksi()
        elif pilih == 3:
            update_catatan_transaksi()
        elif pilih == 4:
            hapus_catatan()
        elif pilih == 5:
            menu_utama_awal()
        else:
            print("⚠️  Pilihan tidak valid!")



def menu_utama_awal():
    print(f"\n{garis_panjang}{"=" * 6}")
    print(f"{garis} 📜 MENU APK 📜 {garis}")
    print(f"{garis_panjang}{"=" * 6}")
    
    create_table_akun()
    create_table_catatan()
    
    while True:
        hitung_saldo_sisa()
        
        
        print("\n1.💳 Tentang Akun")
        print("2.💸 Transaksi")
        print("3.🚪 Keluar")
        pilih = int(input("➡️  Masukkan Pilihan: "))
        if pilih == 1:
            menu_akun()
        elif pilih == 2:
            menu_transaksi()
        elif pilih == 3:
            print("ℹ️  Anda akan keluar dalam hitungan.....")
            for i in range(3, 0 , -1):
                print(i)
                time.sleep(1)
            print("🚪  Anda telah keluar....")
            break
        break
    exit()



def login():
    global nama_akun
    print(f"\n{garis} 🏦 LOGIN 🏦 {garis}")
    
    while True:
        nama_akun = input("\n💳 Masukkan nama akun: ")
        password = input("🔑 Masukkan Password: ")
        
        status = autentikasi_akun_lewat_nama(nama_akun, password)
        if status:
            print(f"\n✅ Berhasil login!")
            menu_utama_awal()
        else:
            print("ℹ️  Nama akun atau password salah")



def menu_paling_utama():
    create_table_akun()
    create_table_catatan()
    
    print(f"\n{garis_panjang}{"=" * 3}")
    print(f"{garis} 🏦 LOGIN 🏦 {garis}")
    print(f"{garis_panjang}{"=" * 3}")
    
    while True:
        print("\n1.💳 Buat Akun")
        print("2.🏦 Login")
        print("3.🚪 Keluar")
        pilihan = int(input("➡️  Masukkan pilihan: "))
        while pilihan < 1 or pilihan > 3:
            print("\n⚠️  Masukkan nomor yang sesuai!")
            pilihan = int(input("➡️  Masukkan pilihan: "))

        if pilihan == 1:
            buat_akun_baru()
        elif pilihan == 2:
            login()
        elif pilihan == 3:
            print("ℹ️  Anda akan keluar dalam hitungan.....")
            for i in range(3, 0 , -1):
                print(i)
                time.sleep(1)
            print("🚪  Anda telah keluar....")
            break
        else:
            print("❌ Inputan salah!")
            break



if __name__ == "__main__":
    menu_paling_utama()