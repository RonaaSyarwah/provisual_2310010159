import mysql.connector

class crud_penerima:
    def __init__(self):
        try:
            self.conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="",  # sesuaikan jika MySQL kamu pakai password
                database="dbvisual3_2310010159"
            )
            self.cursor = self.conn.cursor()
            print("Koneksi ke database berhasil")
        except mysql.connector.Error as err:
            print(f"Koneksi ke database gagal: {err}")
            self.conn = None
            self.cursor = None

    # === CREATE ===
    def simpanpenerima(self, id_penerima, nama, tgl_terima, kategori, alamat, jmlh_terima):
        try:
            sql = "INSERT INTO penerima_zakat (id_penerima, nama, tgl_terima, kategori, alamat, jmlh_terima) VALUES (%s, %s, %s, %s, %s, %s)"
            val = (id_penerima, nama, tgl_terima, kategori, alamat, jmlh_terima)
            self.cursor.execute(sql, val)
            self.conn.commit()
        except Exception as err:
            print(f"Gagal menyimpan data: {err}")

    # === READ ===
    def tampilpenerima(self):
        try:
            self.cursor.execute("SELECT * FROM penerima_zakat")
            return self.cursor.fetchall()
        except Exception as err:
            print(f"Gagal memuat data: {err}")
            return []

    # === UPDATE ===
    def ubahpenerima(self, id_penerima, nama, tgl_terima, kategori, alamat, jmlh_terima):
        try:
            sql = """UPDATE penerima_zakat SET nama=%s, tgl_terima=%s, kategori=%s, alamat=%s, jmlh_terima=%s
                     WHERE id_penerima=%s"""
            val = (nama, tgl_terima, kategori, alamat, jmlh_terima, id_penerima)
            self.cursor.execute(sql, val)
            self.conn.commit()
        except Exception as err:
            print(f"Gagal mengubah data: {err}")

    # === DELETE ===
    def hapuspenerima(self, id_penerima):
        try:
            sql = "DELETE FROM penerima_zakat WHERE id_penerima=%s"
            val = (id_penerima,)
            self.cursor.execute(sql, val)
            self.conn.commit()
        except Exception as err:
            print(f"Gagal menghapus data: {err}")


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
            return
