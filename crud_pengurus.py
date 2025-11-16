import mysql.connector
from PySide6.QtWidgets import QMessageBox

class crud_pengurus:
    def __init__(self):
        try:
            # === Koneksi ke database ===
            self.db = mysql.connector.connect(
                host="localhost",
                user="root",           # sesuaikan dengan user MySQL kamu
                password="",           # jika ada password tambahkan di sini
                database="dbvisual3_2310010159"
            )
            self.cursor = self.db.cursor()  # penting! untuk eksekusi query
        except mysql.connector.Error as err:
            print(f"Koneksi ke database gagal: {err}")
            self.db = None
            self.cursor = None

    # === Menyimpan data baru ===
    def simpanpengurus(self, id_anggota, nama, no_hp, alamat):
        try:
            sql = """
                INSERT INTO pengurus_mesjid (id_anggota, nama, no_hp, alamat)
                VALUES (%s, %s, %s, %s)
            """
            self.cursor.execute(sql, (id_anggota, nama, no_hp, alamat))
            self.db.commit()
            QMessageBox.information(None, "Sukses", "Data pengurus berhasil disimpan!")
        except mysql.connector.Error as err:
            QMessageBox.critical(None, "Error", f"Gagal menyimpan data: {err}")

    # === Mengubah data berdasarkan ID ===
    def ubahpengurus(self, id_anggota, nama, no_hp, alamat):
        try:
            sql = """
                UPDATE pengurus_mesjid
                SET nama=%s, no_hp=%s, alamat=%s
                WHERE id_anggota=%s
            """
            self.cursor.execute(sql, (nama, no_hp, alamat, id_anggota))
            self.db.commit()
            QMessageBox.information(None, "Sukses", "Data pengurus berhasil diubah!")
        except mysql.connector.Error as err:
            QMessageBox.critical(None, "Error", f"Gagal mengubah data: {err}")

    # === Menghapus data berdasarkan ID ===
    def hapuspengurus(self, id_anggota):
        try:
            sql = "DELETE FROM pengurus_mesjid WHERE id_anggota=%s"
            self.cursor.execute(sql, (id_anggota,))
            self.db.commit()
            QMessageBox.information(None, "Sukses", "Data pengurus berhasil dihapus!")
        except mysql.connector.Error as err:
            QMessageBox.critical(None, "Error", f"Gagal menghapus data: {err}")
    
    # === Menampilkan semua data dari tabel ===
    def tampilpengurus(self):
        try:
            if self.cursor:
                self.cursor.execute("SELECT * FROM pengurus_mesjid")
                return self.cursor.fetchall()
            else:
                raise Exception("Kursor tidak aktif")
        except Exception as e:
            print(f"Gagal memuat data: {e}")
            return []
        
    
        ## Untuk Mencari Seluruh nama_perusahaan Pada Table Pengurus_zakat
        # ============ FILTER PENGURUS ============ 
    def filter_pengurus(self, cari):
        try:
            if not self.cursor:
                raise Exception("Kursor tidak aktif")
            query = "SELECT * FROM pengurus_mesjid WHERE nama LIKE %s"
            self.cursor.execute(query, (f"%{cari}%",))
            hasil = self.cursor.fetchall()
            return hasil
        except Exception as e:
            print(f"Terjadi kesalahan saat filter pengurus: {e}")
            return []
