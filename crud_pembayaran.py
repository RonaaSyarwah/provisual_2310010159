import mysql.connector

class crud_pembayaran:
    def __init__(self):
        try:
            self.conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="",
                database="dbvisual3_2310010159"
            )
            self.cursor = self.conn.cursor()
            print("Koneksi ke database dbvisual3_2310010159 berhasil.")
        except Exception as e:
            print(f"Koneksi gagal: {e}")
            self.conn = None
            self.cursor = None

    def simpan_pembayaran(self, id_pembayaran, nama, tgl_byr, jenis_zakat, no_hp, alamat, jumlah_bayar):
        try:
            sql = """INSERT INTO pembayaran_zakat
                     (id_pembayaran, nm, tgl_byr, jenis_zakat, no_hp, alamat, jumlah_bayar)
                     VALUES (%s, %s, %s, %s, %s, %s, %s)"""
            val = (id_pembayaran, nama, tgl_byr, jenis_zakat, no_hp, alamat, jumlah_bayar)
            self.cursor.execute(sql, val)
            self.conn.commit()
        except Exception as e:
            raise Exception(f"Gagal menyimpan data: {e}")

    def ubah_pembayaran(self, id_pembayaran, nama, tgl_byr, jenis_zakat, no_hp, alamat, jumlah_bayar):
        try:
            sql = """UPDATE pembayaran_zakat
                     SET nm=%s, tgl_byr=%s, jenis_zakat=%s, no_hp=%s, alamat=%s, jumlah_bayar=%s
                     WHERE id_pembayaran=%s"""
            val = (nama, tgl_byr, jenis_zakat, no_hp, alamat, jumlah_bayar, id_pembayaran)
            self.cursor.execute(sql, val)
            self.conn.commit()
        except Exception as e:
            raise Exception(f"Gagal mengubah data: {e}")

    def hapus_pembayaran(self, id_pembayaran):
        try:
            sql = "DELETE FROM pembayaran_zakat WHERE id_pembayaran=%s"
            val = (id_pembayaran,)
            self.cursor.execute(sql, val)
            self.conn.commit()
        except Exception as e:
            raise Exception(f"Gagal menghapus data: {e}")

    def tampil_pembayaran(self):
        try:
            self.cursor.execute("SELECT * FROM pembayaran_zakat")
            hasil = self.cursor.fetchall()
            return hasil
        except Exception as e:
            raise Exception(f"Gagal mengambil data: {e}")
        
    ## Untuk Mencari Seluruh nama_perusahaan Pada Table Pembayaran_zakat
    # ============ FILTER PEMBAYARAN ============
    
    
    def filter_pembayaran(self, cari):
        try:
            aksiCur = self.conn.cursor()
            query = "SELECT * FROM pembayaran_zakat WHERE nm LIKE %s"
            aksiCur.execute(query, (f"%{cari}%",))
            hasil = aksiCur.fetchall()
            return hasil
        except Exception as e:
            print(f"Terjadi kesalahan saat filter pembayaran: {e}")
            return []





