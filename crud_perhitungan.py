import mysql.connector

class crud_perhitungan:
    def __init__(self):
        try:
            self.conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="",
                database="dbvisual3_2310010159"
            )
            self.cursor = self.conn.cursor()
            print("Koneksi ke database perhitungan_zakat berhasil.")
        except mysql.connector.Error as err:
            print(f"Koneksi gagal: {err}")
            self.conn = None
            self.cursor = None

    # ==========================
    # CREATE
    # ==========================
    def simpanPerhitungan(self, id_hitungan, id_anggota, id_pembayaran, id_penerima,
                           tgl_hitung, jumlah, jumlah_orang, hasil_hitung):
        try:
            sql = """
                INSERT INTO perhitungan_zakat
                (id_hitungan, id_anggota, id_pembayaran, id_penerima,
                 tgl_hitung, jumlah, jumlah_orang, hasil_hitung)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """
            val = (id_hitungan, id_anggota, id_pembayaran, id_penerima,
                   tgl_hitung, jumlah, jumlah_orang, hasil_hitung)
            self.cursor.execute(sql, val)
            self.conn.commit()
        except Exception as err:
            print(f"Gagal menyimpan data perhitungan: {err}")

    # ==========================
    # UPDATE
    # ==========================
    def ubahPerhitungan(self, id_hitungan, id_anggota, id_pembayaran, id_penerima,
                         tgl_hitung, jumlah, jumlah_orang, hasil_hitung):
        try:
            sql = """
                UPDATE perhitungan_zakat
                SET id_anggota=%s, id_pembayaran=%s, id_penerima=%s,
                    tgl_hitung=%s, jumlah=%s, jumlah_orang=%s, hasil_hitung=%s
                WHERE id_hitungan=%s
            """
            val = (id_anggota, id_pembayaran, id_penerima,
                   tgl_hitung, jumlah, jumlah_orang, hasil_hitung, id_hitungan)
            self.cursor.execute(sql, val)
            self.conn.commit()
        except Exception as err:
            print(f"Gagal mengubah data perhitungan: {err}")

    # ==========================
    # DELETE
    # ==========================
    def hapusPerhitungan(self, id_hitungan):
        try:
            sql = "DELETE FROM perhitungan_zakat WHERE id_hitungan=%s"
            val = (id_hitungan,)
            self.cursor.execute(sql, val)
            self.conn.commit()
        except Exception as err:
            print(f"Gagal menghapus data perhitungan: {err}")

    # ==========================
    # TAMPILKAN SEMUA DATA
    # ==========================
    def tampil_perhitungan(self):
        try:
            if not self.cursor:
                raise Exception("Kursor tidak aktif")
            self.cursor.execute("SELECT * FROM perhitungan_zakat")
            hasil = self.cursor.fetchall()
            return hasil
        except Exception as e:
            raise Exception(f"Gagal mengambil data perhitungan: {e}")

    # ==========================
    # FILTER PERHITUNGAN
    # ==========================
    def filter_perhitungan(self, cari):
        try:
            if not self.cursor:
                raise Exception("Kursor tidak aktif")

            # Filter berdasarkan id_penerima, bisa diganti sesuai kebutuhan
            query = "SELECT * FROM perhitungan_zakat WHERE id_penerima LIKE %s"
            self.cursor.execute(query, (f"%{cari}%",))
            hasil = self.cursor.fetchall()
            return hasil

        except Exception as e:
            print(f"Terjadi kesalahan saat filter perhitungan: {e}")
            return []
