from apk_db import connect
import sqlite3


class Akun:
    def __init__(self, id_akun, nama_akun, password, saldo, tanggal_pengisian):
        self.id_akun = id_akun
        self.nama_akun = nama_akun
        self.password = password
        self.saldo = saldo
        self.tanggal_pengisian = tanggal_pengisian
        
        
    def tampilkan_info_akun(self):
        print("\n---------------------------------------------")
        print(f"💳 ID Akun             : {self.id_akun}")
        print(f"💳 Nama Akun           : {self.nama_akun}")
        print(f"💰 Saldo Akun Awal     : {self.saldo:,}")
        print(f"📜 Tanggal isi saldo   : {self.tanggal_pengisian}")
        print("----------------------------------------------")
        

    @classmethod
    def row_to_obj_akun(cls, row):
        return cls(
            id_akun= row[0],
            nama_akun=row[1],
            password=row[2],
            saldo= row[3],
            tanggal_pengisian= row[4]
        )



class CatatanTransaksi:
    def __init__(self, id_transaksi, jumlah, tipe, kategori, deskripsi, akun_sumber, akun_tujuan, tanggal, jam_transaksi):
        self.id_transaksi = id_transaksi
        self.jumlah = jumlah
        self.tipe = tipe
        self.kategori = kategori
        self.deskripsi = deskripsi
        self.akun_sumber = akun_sumber
        self.akun_tujuan = akun_tujuan
        self.tanggal = tanggal
        self.jam_transaksi = jam_transaksi


    def tampilkan_info_transaksi(self):
        print("\n----------------------------------------------")
        print(f"📜 ID Transaksi     : {self.id_transaksi}")
        print(f"💰 Jumlah           : {self.jumlah:,}")
        print(f"⇆  Tipe             : {self.tipe}")
        print(f"🏷️  Kategori         : {self.kategori}")
        print(f"✍️  Deskripsi        : {self.deskripsi}")
        print(f"💳 Akun Sumber      : {self.akun_sumber}")
        print(f"➡️  Akun Tujuan      : {self.akun_tujuan}")
        print(f"🗓️  Tanggal          : {self.tanggal}")
        print(f"⏱️  Jam              : {self.jam_transaksi}")
        print("-----------------------------------------------")
    
    
    @classmethod
    def row_to_obj_transaksi(cls, row):
        return cls(
            id_transaksi = row[0],
            jumlah = row[1],
            tipe = row[2],
            kategori = row[3],
            deskripsi = row[4],
            akun_sumber = row[5],
            akun_tujuan = row[6],
            tanggal = row[7],
            jam_transaksi = row[8]
        )



# PER - AKUNNAN
def buat_akun(akun_obj):
    conn = connect()
    if not conn: return False
    
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
                    INSERT INTO akun_bank (nama_akun, password, saldo, tanggal_pengisian) VALUES (?,?,?,?)
                    ''', (akun_obj.nama_akun, akun_obj.password, akun_obj.saldo, akun_obj.tanggal_pengisian))
        conn.commit()
        return True
    except sqlite3.Error as e:
        print(f"❌ Gagal membuat akun : {e}")
        return False
    finally:
        conn.close()


def lihat_data_akun():
    conn = connect()
    if not conn: return []
    
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM akun_bank ORDER BY id_akun")
    hasil_sql = cursor.fetchall()
    conn.close()
    
    catatan_akun = []
    for row in hasil_sql:
        catatan_akun.append(Akun.row_to_obj_akun(row))
    
    return catatan_akun


def update_akun(id_akun, nama_akun, password, tanggal_pengisian):
    conn = connect()
    if not conn: return False
    
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
                    UPDATE akun_bank SET nama_akun = ?, password = ?, tanggal_pengisian = ?  WHERE id_akun = ?
                    ''', (nama_akun, password, tanggal_pengisian, id_akun))
        conn.commit()
        return cursor.rowcount > 0
    except sqlite3.Error as e:
        print(f"❌ Gagal saat meng-update akun: {e}")
        return False
    finally:
        conn.close()


def delete_akun(id_akun, password):
    conn = connect()
    if not conn: return False
    
    cursor = conn.cursor()

    try:
        cursor.execute("DELETE FROM akun_bank WHERE id_akun = ? AND password = ?", (id_akun, password))
        conn.commit()
        return cursor.rowcount > 0
    except sqlite3.Error as e:
        print(f"❌ Gagal menghapus akun: {e}")
        return False
    finally:
        conn.close()



def autentikasi_akun(nama_akun, password):
    conn = connect()
    if not conn: return False
    
    cursor = conn.cursor()
    nama_akun = None
    
    try:
        cursor.execute("SELECT nama_akun, password FROM akun_bank WHERE nama_akun = ? AND password = ?", (nama_akun, password))
        hasil = cursor.fetchone()
        
        if hasil:
            nama_akun = hasil[0]
            return nama_akun, True
        else:
            return None, False
    except sqlite3.Error as e:
        print(f"❌ SQL ERROR saat autentikasi: {e}")
        return False
    finally:
        conn.close()



def autentikasi_akun_lewat_nama(nama_akun, password):
    conn = connect()
    if not conn: return False
    
    cursor = conn.cursor()
    
    try:
        cursor.execute("SELECT nama_akun, password FROM akun_bank WHERE nama_akun = ? AND password = ?", (nama_akun, password))
        hasil = cursor.fetchone()
        if hasil:
            return True
        else:
            return False
    except sqlite3.Error as e:
        print(f"❌ SQL ERROR saat autentikasi: {e}")
        return False
    finally:
        conn.close()



def autentikasi_nama_akun(nama_akun, password):
    conn = connect()
    if not conn: return False
    
    cursor = conn.cursor()
    nama_akun = None
    
    
    try:
        cursor.execute("SELECT nama_akun, password FROM akun_bank WHERE nama_akun = ? AND password = ?", (nama_akun,password))
        
        hasil = cursor.fetchone()
    
        if hasil:
            nama_akun = hasil[0]
            return nama_akun, True
        else:
            return None, False
    except sqlite3.Error as e:
        print(f"❌ SQL ERROR saat autentikasi: {e}")
        return None, False
    finally:
        conn.close()




#################
#################
################################################################
#################
#################




# PER TRANSAKSI - AN
def buat_transaksi(transaksi):
    conn = connect()
    if not conn: return False
    
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
                    INSERT INTO catatan_transaksi (jumlah, tipe, kategori, deskripsi, akun_sumber, akun_tujuan, tanggal, jam_transaksi)
                    VALUES (?,?,?,?,?,?,?,?)
                    ''',(transaksi.jumlah, transaksi.tipe, transaksi.kategori, transaksi.deskripsi, transaksi.akun_sumber, transaksi.akun_tujuan, transaksi.tanggal, transaksi.jam_transaksi) )
        conn.commit()
        return True
    except sqlite3.Error as e:
        print(f"❌ Gagal bertransaksi: {e}")
        return False
    finally:
        conn.close()



def lihat_semua_transaksi():
    conn = connect()
    if not conn: return []
    
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM catatan_transaksi ORDER BY id_transaksi") 
    hasil_sql = cursor.fetchall()
    conn.close()
    
    catatan_transaksi = []
    for row in hasil_sql:
        catatan_transaksi.append(CatatanTransaksi.row_to_obj_transaksi(row))
        
    return catatan_transaksi



def update_transaksi(id_transaksi, kategori, deskripsi):
    conn = connect()
    if not conn: return False
    
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
                    UPDATE catatan_transaksi SET kategori = ?, deskripsi = ? WHERE id_transaksi = ?
                    ''', (kategori, deskripsi, id_transaksi))
        conn.commit()
        return cursor.rowcount > 0
    except sqlite3.Error as e:
        print(f"❌ Gagal meng-update catatan transaksi : {e}")
        return False
    finally:
        conn.close()



def hapus_data_transaksi(id_transaksi):
    conn = connect()
    if not conn: return False
    
    cursor = conn.cursor()
    
    try:
        cursor.execute("DELETE FROM catatan_transaksi WHERE id_transaksi = ?", (id_transaksi,))
        conn.commit()
        return cursor.rowcount > 0
    except sqlite3.Error as e:
        print(f"❌ Gagal menghapus data transaksi : {e}")
