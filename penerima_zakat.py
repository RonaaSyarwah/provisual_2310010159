from PySide6.QtWidgets import QWidget, QMessageBox, QTableWidgetItem, QLineEdit
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud_penerima import crud_penerima
from PySide6.QtCore import QDate



class penerima_zakat(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        filenya = QFile("form_penerima.ui")
        filenya.open(QFile.ReadOnly)

        muatFile = QUiLoader()
        self.form = muatFile.load(filenya, self)
        filenya.close()

        self.aksi = crud_penerima()

        # Hubungkan tombol
        self.form.btnsimpan.clicked.connect(self.simpan)
        self.form.btnubah.clicked.connect(self.ubah)
        self.form.btnhapus.clicked.connect(self.hapus)
        self.form.tablePenerima.cellClicked.connect(self.isi_form_dari_tabel)
        
        # === Hubungkan QLineEdit aksiCari ke filter_penerima ===
        self.form.aksiCari.textChanged.connect(self.filter_penerima)

        # Load data awal
        self.tampil_data()

    def tampil_data(self):
        try:
            data = self.aksi.tampilpenerima()
            tabel = self.form.tablePenerima
            tabel.setRowCount(0)
            tabel.setColumnCount(6)
            tabel.setHorizontalHeaderLabels(["ID Penerima", "Nama", "Tanggal Terima", "Kategori", "Alamat", "Jumlah Terima"])

            for row_num, row_data in enumerate(data):
                tabel.insertRow(row_num)
                for col_num, value in enumerate(row_data):
                    tabel.setItem(row_num, col_num, QTableWidgetItem(str(value)))
        except Exception as err:
            QMessageBox.critical(self, "Error", f"Gagal memuat data: {err}")

    def simpan(self):
        id_penerima = self.form.idPenerimaEdit.text().strip()
        nama = self.form.namaEdit.text().strip()
        tgl_terima = self.form.tglTerimaEdit.date().toString("yyyy-MM-dd")
        kategori = self.form.kategoriCombo.currentText().strip()
        alamat = self.form.alamatEdit.text().strip()
        jmlh_terima = self.form.jmlhTerimaEdit.text().strip()

        # ================= VALIDASI =================
        if id_penerima == "":
            QMessageBox.warning(self, "Peringatan", "ID Penerima tidak boleh kosong!")
            return
        elif nama == "":
            QMessageBox.warning(self, "Peringatan", "Nama tidak boleh kosong!")
            return
        elif kategori == "" or kategori == "- Pilih Kategori -":
            QMessageBox.warning(self, "Peringatan", "Kategori harus dipilih!")
            return
        elif alamat == "":
            QMessageBox.warning(self, "Peringatan", "Alamat tidak boleh kosong!")
            return
        elif jmlh_terima == "":
            QMessageBox.warning(self, "Peringatan", "Jumlah terima tidak boleh kosong!")
            return
        elif not jmlh_terima.isdigit():
            QMessageBox.warning(self, "Peringatan", "Jumlah terima harus berupa angka!")
            return
        # ==================================================

        try:
            self.aksi.simpanpenerima(id_penerima, nama, tgl_terima, kategori, alamat, jmlh_terima)
            QMessageBox.information(self, "Info", "Data berhasil disimpan")
            self.tampil_data()
            self.bersihkan()
        except Exception as err:
            QMessageBox.critical(self, "Error", f"Gagal menyimpan data: {err}")


    def ubah(self):
        id_penerima = self.form.idPenerimaEdit.text().strip()
        nama = self.form.namaEdit.text().strip()
        tgl_terima = self.form.tglTerimaEdit.date().toString("yyyy-MM-dd")
        kategori = self.form.kategoriCombo.currentText().strip()
        alamat = self.form.alamatEdit.text().strip()
        jmlh_terima = self.form.jmlhTerimaEdit.text().strip()

        # ================= VALIDASI =================
        if id_penerima == "":
            QMessageBox.warning(self, "Peringatan", "Pilih data penerima yang ingin diubah!")
            return
        elif nama == "":
            QMessageBox.warning(self, "Peringatan", "Nama tidak boleh kosong!")
            return
        elif kategori == "" or kategori == "- Pilih Kategori -":
            QMessageBox.warning(self, "Peringatan", "Kategori harus dipilih!")
            return
        elif alamat == "":
            QMessageBox.warning(self, "Peringatan", "Alamat tidak boleh kosong!")
            return
        elif jmlh_terima == "":
            QMessageBox.warning(self, "Peringatan", "Jumlah terima tidak boleh kosong!")
            return
        elif not jmlh_terima.isdigit():
            QMessageBox.warning(self, "Peringatan", "Jumlah terima harus berupa angka!")
            return
        # ==================================================

        try:
            self.aksi.ubahpenerima(id_penerima, nama, tgl_terima, kategori, alamat, jmlh_terima)
            QMessageBox.information(self, "Info", "Data berhasil diubah")
            self.tampil_data()
            self.bersihkan()
        except Exception as err:
            QMessageBox.critical(self, "Error", f"Gagal mengubah data: {err}")


    def hapus(self):
        id_penerima = self.form.idPenerimaEdit.text().strip()

        # ================= VALIDASI =================
        if id_penerima == "":
            QMessageBox.warning(self, "Peringatan", "Pilih data yang ingin dihapus!")
            return
        # ==================================================

        konfirmasi = QMessageBox.question(
            self,
            "Konfirmasi Hapus",
            f"Apakah Anda yakin ingin menghapus penerima dengan ID '{id_penerima}'?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if konfirmasi == QMessageBox.Yes:
            try:
                self.aksi.hapuspenerima(id_penerima)
                QMessageBox.information(self, "Info", "Data berhasil dihapus")
                self.tampil_data()
                self.bersihkan()
            except Exception as err:
                QMessageBox.critical(self, "Error", f"Gagal menghapus data: {err}")


    def isi_form_dari_tabel(self, row, column):
        tabel = self.form.tablePenerima
        self.form.idPenerimaEdit.setText(tabel.item(row, 0).text())
        self.form.namaEdit.setText(tabel.item(row, 1).text())
        self.form.tglTerimaEdit.setDate(QDate.currentDate())
        self.form.kategoriCombo.setCurrentText(tabel.item(row, 3).text())
        self.form.alamatEdit.setText(tabel.item(row, 4).text())
        self.form.jmlhTerimaEdit.setText(tabel.item(row, 5).text())
        
    
    # ================================================================
    # FILTER PENERIMA
    # ================================================================

    def filter_penerima(self):
        try:
            cari = self.form.aksiCari.text()  # ambil teks dari QLineEdit aksiCari
            data = self.aksi.tampilpenerima()  # selalu ambil semua data

            tabel = self.form.tablePenerima
            tabel.setRowCount(0)
            tabel.setColumnCount(6)
            tabel.setHorizontalHeaderLabels(["ID Penerima", "Nama", "Tanggal Terima", "Kategori", "Alamat", "Jumlah Terima"])

            for row_data in data:
                # cek apakah salah satu kolom mengandung kata kunci cari
                if cari.strip() == "" or any(cari.lower() in str(value).lower() for value in row_data):
                    row_num = tabel.rowCount()
                    tabel.insertRow(row_num)
                    for col_num, value in enumerate(row_data):
                        tabel.setItem(row_num, col_num, QTableWidgetItem(str(value)))

        except Exception as err:
            QMessageBox.critical(self, "Error", f"Gagal memfilter data: {err}")

    def bersihkan(self):
        self.form.idPenerimaEdit.clear()
        self.form.namaEdit.clear()
        self.form.alamatEdit.clear()
        self.form.jmlhTerimaEdit.clear()

