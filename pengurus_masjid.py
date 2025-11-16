from PySide6.QtWidgets import QApplication, QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud_pengurus import crud_pengurus


class pengurus_masjid(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        # === Load file UI ===
        filenya = QFile("form_pengurus_masjid.ui")
        filenya.open(QFile.ReadOnly)

        muatFile = QUiLoader()
        self.form_pengurus_masjid = muatFile.load(filenya, self)
        filenya.close()

        # === Objek CRUD ===
        self.aksicrud = crud_pengurus()

        # === Hubungkan tombol ke fungsi ===
        self.form_pengurus_masjid.btnsimpan.clicked.connect(self.aksisimpanpengurus)
        self.form_pengurus_masjid.btnubah.clicked.connect(self.aksiubahpengurus)
        self.form_pengurus_masjid.btnhapus.clicked.connect(self.aksihapuspengurus)

        # === Tampilkan data di tabel saat awal ===
        self.tampil_data_pengurus()

        # === Klik baris tabel isi form ===
        self.form_pengurus_masjid.tablePengurus.cellClicked.connect(self.isi_form_dari_tabel)

        # === Hubungkan QLineEdit aksiCari ke filter_pengurus ===
        self.form_pengurus_masjid.aksiCari.textChanged.connect(self.filter_pengurus)

    def aksisimpanpengurus(self):
        id_anggota = self.form_pengurus_masjid.idAnggotaEdit.text().strip()
        nama = self.form_pengurus_masjid.namaEdit.text().strip()
        no_hp = self.form_pengurus_masjid.noHpEdit.text().strip()
        alamat = self.form_pengurus_masjid.alamatEdit.text().strip()

        # ==================== VALIDASI ====================
        if id_anggota == "":
            QMessageBox.warning(self, "Peringatan", "ID Anggota tidak boleh kosong!")
            return
        elif nama == "":
            QMessageBox.warning(self, "Peringatan", "Nama tidak boleh kosong!")
            return
        elif no_hp == "":
            QMessageBox.warning(self, "Peringatan", "Nomor HP tidak boleh kosong!")
            return
        elif not no_hp.isdigit():
            QMessageBox.warning(self, "Peringatan", "Nomor HP harus berupa angka!")
            return
        elif alamat == "":
            QMessageBox.warning(self, "Peringatan", "Alamat tidak boleh kosong!")
            return
        # ==================================================

        try:
            self.aksicrud.simpanpengurus(id_anggota, nama, no_hp, alamat)
            QMessageBox.information(self, "Sukses", "Data pengurus berhasil disimpan")
            self.tampil_data_pengurus()
            self.bersihkan_form()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal menyimpan data: {e}")


    def aksiubahpengurus(self):
        id_anggota = self.form_pengurus_masjid.idAnggotaEdit.text().strip()
        nama = self.form_pengurus_masjid.namaEdit.text().strip()
        no_hp = self.form_pengurus_masjid.noHpEdit.text().strip()
        alamat = self.form_pengurus_masjid.alamatEdit.text().strip()

        # ==================== VALIDASI ====================
        if id_anggota == "":
            QMessageBox.warning(self, "Peringatan", "Pilih data pengurus yang ingin diubah!")
            return
        elif nama == "":
            QMessageBox.warning(self, "Peringatan", "Nama tidak boleh kosong!")
            return
        elif no_hp == "":
            QMessageBox.warning(self, "Peringatan", "Nomor HP tidak boleh kosong!")
            return
        elif not no_hp.isdigit():
            QMessageBox.warning(self, "Peringatan", "Nomor HP harus berupa angka!")
            return
        elif alamat == "":
            QMessageBox.warning(self, "Peringatan", "Alamat tidak boleh kosong!")
            return
        # ==================================================

        try:
            self.aksicrud.ubahpengurus(id_anggota, nama, no_hp, alamat)
            QMessageBox.information(self, "Sukses", "Data pengurus berhasil diubah")
            self.tampil_data_pengurus()
            self.bersihkan_form()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal mengubah data: {e}")


    def aksihapuspengurus(self):
        id_anggota = self.form_pengurus_masjid.idAnggotaEdit.text().strip()

        # ==================== VALIDASI ====================
        if id_anggota == "":
            QMessageBox.warning(self, "Peringatan", "Pilih data yang ingin dihapus terlebih dahulu!")
            return
        # ==================================================

        konfirmasi = QMessageBox.question(
            self,
            "Konfirmasi Hapus",
            f"Apakah Anda yakin ingin menghapus data pengurus dengan ID '{id_anggota}'?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if konfirmasi == QMessageBox.Yes:
            try:
                self.aksicrud.hapuspengurus(id_anggota)
                QMessageBox.information(self, "Sukses", "Data pengurus berhasil dihapus")
                self.tampil_data_pengurus()
                self.bersihkan_form()
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Gagal menghapus data: {e}")


    # ================================================================
    # TAMPILKAN DATA DI TABEL
    # ================================================================
    def tampil_data_pengurus(self):
        try:
            data_pengurus = self.aksicrud.tampilpengurus()
            tabel = self.form_pengurus_masjid.tablePengurus
            tabel.setRowCount(0)
            tabel.setColumnCount(4)
            tabel.setHorizontalHeaderLabels(["ID Anggota", "Nama", "No HP", "Alamat"])

            for row_num, row_data in enumerate(data_pengurus):
                tabel.insertRow(row_num)
                for col_num, value in enumerate(row_data):
                    tabel.setItem(row_num, col_num, QTableWidgetItem(str(value)))

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal memuat data: {e}")

    # ================================================================
    # ISI FORM DARI TABEL
    # ================================================================
    def isi_form_dari_tabel(self, row, column):
        tabel = self.form_pengurus_masjid.tablePengurus
        self.form_pengurus_masjid.idAnggotaEdit.setText(tabel.item(row, 0).text())
        self.form_pengurus_masjid.namaEdit.setText(tabel.item(row, 1).text())
        self.form_pengurus_masjid.noHpEdit.setText(tabel.item(row, 2).text())
        self.form_pengurus_masjid.alamatEdit.setText(tabel.item(row, 3).text())

    # ================================================================
    # FILTER PENGURUS
    # ================================================================
    def filter_pengurus(self):
        try:
            cari = self.form_pengurus_masjid.aksiCari.text()  # ambil teks dari QLineEdit aksiCari
            if cari.strip() == "":
                data = self.aksicrud.tampilpengurus()
            else:
                data = self.aksicrud.filter_pengurus(cari)

            tabel = self.form_pengurus_masjid.tablePengurus
            tabel.setRowCount(0)
            tabel.setColumnCount(4)
            tabel.setHorizontalHeaderLabels(["ID Anggota", "Nama", "No HP", "Alamat"])

            for row_num, row_data in enumerate(data):
                tabel.insertRow(row_num)
                for col_num, value in enumerate(row_data):
                    tabel.setItem(row_num, col_num, QTableWidgetItem(str(value)))

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    # ================================================================
    # BERSIHKAN FORM
    # ================================================================
    def bersihkan_form(self):
        self.form_pengurus_masjid.idAnggotaEdit.clear()
        self.form_pengurus_masjid.namaEdit.clear()
        self.form_pengurus_masjid.noHpEdit.clear()
        self.form_pengurus_masjid.alamatEdit.clear()


# ================================================================
# MAIN PROGRAM
# ================================================================
if __name__ == "__main__":
    app = QApplication([])
    window = pengurus_masjid()
    window.form_pengurus_masjid.show()
    app.exec()
