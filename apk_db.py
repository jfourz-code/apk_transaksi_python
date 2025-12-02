import sqlite3


def connect():
    try:
        conn = sqlite3.connect("Catatan-Transaksi.db")
        return conn
    except sqlite3.Error as e:
        print(f"Gagal saat menconnect ke data base: {e}")
        return False


def create_table_catatan():
    conn = connect()
    
    cursor = conn.cursor()
    
    cursor.execute('''
                CREATE TABLE IF NOT EXISTS catatan_transaksi(
                    id_transaksi INTEGER PRIMARY KEY AUTOINCREMENT,
                    jumlah INTEGER,
                    tipe TEXT,
                    kategori TEXT,
                    deskripsi TEXT,
                    akun_sumber TEXT,
                    akun_tujuan TEXT,
                    tanggal TEXT,
                    jam_transaksi TEXT
                )
                ''')
    
    conn.commit()
    conn.close()


def create_table_akun():
    conn = connect()
    
    cursor = conn.cursor()

    cursor.execute('''
                CREATE TABLE IF NOT EXISTS akun_bank(
                    id_akun INTEGER PRIMARY KEY AUTOINCREMENT,
                    nama_akun TEXT,
                    password TEXT,
                    saldo INTEGER,
                    tanggal_pengisian TEXT
                )
                ''')
    
    conn.commit()
    conn.close()






