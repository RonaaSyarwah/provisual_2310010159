from PySide6.QtWidgets import QApplication, QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtCore import QFile, QDate
from PySide6.QtUiTools import QUiLoader
from crud_pembayaran import crud_pembayaran

class pembayaran_zakat(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        filenya = QFile("form_pembayaran.ui")
        filenya.open(QFile.ReadOnly)

        muatFile = QUiLoader()
        self.form = muatFile.load(filenya, self)
        filenya.close()

        self.crud = crud_pembayaran()

        # Tombol
        self.form.btnSimpan.clicked.connect(self.simpan)
        self.form.btnUbah.clicked.connect(self.ubah)
        self.form.btnHapus.clicked.connect(self.hapus)
        self.form.tablePembayaran.cellClicked.connect(self.isi_form_dari_tabel)

        # 🔍 Hubungkan editCari ke filter
        self.form.editCari.textChanged.connect(self.filter_pembayaran)

        # Tampilkan data awal
        self.tampil_data()

    def simpan(self):
        id_pembayaran = self.form.idPembayaranEdit.text().strip()
        nama = self.form.namaEdit.text().strip()
        tgl_byr = self.form.tglBayarEdit.date().toString("yyyy-MM-dd")
        jenis_zakat = self.form.jenisZakatEdit.text().strip()
        no_hp = self.form.noHpEdit.text().strip()
        alamat = self.form.alamatEdit.text().strip()
        jumlah_bayar = self.form.jumlahBayarEdit.text().strip()

        # ======= VALIDASI =======
        if id_pembayaran == "":
            QMessageBox.warning(self, "Peringatan", "ID Pembayaran tidak boleh kosong!")
            return
        elif nama == "":
            QMessageBox.warning(self, "Peringatan", "Nama tidak boleh kosong!")
            return
        elif jenis_zakat == "":
            QMessageBox.warning(self, "Peringatan", "Jenis zakat tidak boleh kosong!")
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
        elif jumlah_bayar == "":
            QMessageBox.warning(self, "Peringatan", "Jumlah bayar tidak boleh kosong!")
            return
        elif not jumlah_bayar.isdigit():
            QMessageBox.warning(self, "Peringatan", "Jumlah bayar harus berupa angka!")
            return
        # ======= END VALIDASI =======

        try:
            self.crud.simpan_pembayaran(id_pembayaran, nama, tgl_byr, jenis_zakat, no_hp, alamat, jumlah_bayar)
            QMessageBox.information(self, "Sukses", "Data berhasil disimpan")
            self.tampil_data()
            self.bersihkan()
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def ubah(self):
        id_pembayaran = self.form.idPembayaranEdit.text().strip()
        nama = self.form.namaEdit.text().strip()
        tgl_byr = self.form.tglBayarEdit.date().toString("yyyy-MM-dd")
        jenis_zakat = self.form.jenisZakatEdit.text().strip()
        no_hp = self.form.noHpEdit.text().strip()
        alamat = self.form.alamatEdit.text().strip()
        jumlah_bayar = self.form.jumlahBayarEdit.text().strip()

        # ======= VALIDASI =======
        if id_pembayaran == "":
            QMessageBox.warning(self, "Peringatan", "ID Pembayaran belum dipilih!")
            return
        elif nama == "":
            QMessageBox.warning(self, "Peringatan", "Nama tidak boleh kosong!")
            return
        elif jenis_zakat == "":
            QMessageBox.warning(self, "Peringatan", "Jenis zakat tidak boleh kosong!")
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
        elif jumlah_bayar == "":
            QMessageBox.warning(self, "Peringatan", "Jumlah bayar tidak boleh kosong!")
            return
        elif not jumlah_bayar.isdigit():
            QMessageBox.warning(self, "Peringatan", "Jumlah bayar harus berupa angka!")
            return
        # ======= END VALIDASI =======

        try:
            self.crud.ubah_pembayaran(id_pembayaran, nama, tgl_byr, jenis_zakat, no_hp, alamat, jumlah_bayar)
            QMessageBox.information(self, "Sukses", "Data berhasil diubah")
            self.tampil_data()
            self.bersihkan()
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def hapus(self):
        id_pembayaran = self.form.idPembayaranEdit.text().strip()

        # ======= VALIDASI =======
        if id_pembayaran == "":
            QMessageBox.warning(self, "Peringatan", "Pilih data yang ingin dihapus!")
            return
        # ======= END VALIDASI =======

        konfirmasi = QMessageBox.question(
            self,
            "Konfirmasi Hapus",
            f"Apakah Anda yakin ingin menghapus data dengan ID '{id_pembayaran}'?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if konfirmasi == QMessageBox.Yes:
            try:
                self.crud.hapus_pembayaran(id_pembayaran)
                QMessageBox.information(self, "Sukses", "Data berhasil dihapus")
                self.tampil_data()
                self.bersihkan()
            except Exception as e:
                QMessageBox.critical(self, "Error", str(e))


    def tampil_data(self):
        try:
            data = self.crud.tampil_pembayaran()
            tabel = self.form.tablePembayaran
            tabel.setRowCount(0)
            tabel.setColumnCount(7)
            tabel.setHorizontalHeaderLabels(["ID Pembayaran", "Nama", "Tanggal", "Jenis Zakat", "No HP", "Alamat", "Jumlah Bayar"])

            for row_num, row_data in enumerate(data):
                tabel.insertRow(row_num)
                for col_num, value in enumerate(row_data):
                    tabel.setItem(row_num, col_num, QTableWidgetItem(str(value)))
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def isi_form_dari_tabel(self, row, column):
        tabel = self.form.tablePembayaran
        self.form.idPembayaranEdit.setText(tabel.item(row, 0).text())
        self.form.namaEdit.setText(tabel.item(row, 1).text())
        self.form.tglBayarEdit.setDate(QDate.fromString(tabel.item(row, 2).text(), "yyyy-MM-dd"))
        self.form.jenisZakatEdit.setText(tabel.item(row, 3).text())
        self.form.noHpEdit.setText(tabel.item(row, 4).text())
        self.form.alamatEdit.setText(tabel.item(row, 5).text())
        self.form.jumlahBayarEdit.setText(tabel.item(row, 6).text())


    def filter_pembayaran(self, cari):
        try:
            if cari.strip() == "":
                data = self.crud.tampil_pembayaran()
            else:
                data = self.crud.filter_pembayaran(cari)

            tabel = self.form.tablePembayaran
            tabel.setRowCount(0)
            tabel.setColumnCount(7)
            tabel.setHorizontalHeaderLabels(
                ["ID Pembayaran", "Nama", "Tanggal", "Jenis Zakat", "No HP", "Alamat", "Jumlah Bayar"]
            )

            for row_num, row_data in enumerate(data):
                tabel.insertRow(row_num)
                for col_num, value in enumerate(row_data):
                    tabel.setItem(row_num, col_num, QTableWidgetItem(str(value)))

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def bersihkan(self):
        self.form.idPembayaranEdit.clear()
        self.form.namaEdit.clear()
        self.form.jenisZakatEdit.clear()
        self.form.noHpEdit.clear()
        self.form.alamatEdit.clear()
        self.form.jumlahBayarEdit.clear()
        self.form.tglBayarEdit.setDate(QDate.currentDate())


if __name__ == "__main__":
    app = QApplication([])
    window = pembayaran_zakat()
    window.form.show()
    app.exec()
