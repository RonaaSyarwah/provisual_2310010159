from PySide6.QtWidgets import QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtCore import QFile, QDate
from PySide6.QtUiTools import QUiLoader
from crud_perhitungan import crud_perhitungan
import mysql.connector

class perhitungan_zakat(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        loader = QUiLoader()
        ui_file = QFile("form_perhitungan.ui")
        ui_file.open(QFile.ReadOnly)
        self.form = loader.load(ui_file, self)
        ui_file.close()

        # CRUD
        self.crud = crud_perhitungan()
        self.koneksi_lokal()

        # Tombol
        self.form.btnPrint.clicked.connect(self.hitung_total)
        self.form.btnSimpan.clicked.connect(self.simpan_data)
        self.form.btnUbah.clicked.connect(self.ubah_data)
        self.form.btnHapus.clicked.connect(self.hapus_data)

        # Combobox
        self.load_pengurus()
        self.load_pembayaran()
        self.load_penerima()

        # Tabel
        self.form.tablePerhitungan.cellClicked.connect(self.isi_form_dari_tabel)

        # Filter
        self.form.aksiCari.textChanged.connect(self.filter_perhitungan)

        # Tampilkan data awal
        self.tampil_data()

    def koneksi_lokal(self):
        self.db = mysql.connector.connect(
            host="localhost", user="root", password="", database="dbvisual3_2310010159"
        )
        self.cursor = self.db.cursor()

    # === Combobox load ===
    def load_pengurus(self):
        self.cursor.execute("SELECT id_anggota, nama FROM pengurus_mesjid")
        self.form.cmbPengurus.clear()
        for id, nama in self.cursor.fetchall():
            self.form.cmbPengurus.addItem(nama, id)

    def load_pembayaran(self):
        self.cursor.execute("SELECT id_pembayaran, nm FROM pembayaran_zakat")
        self.form.cmbPembayaran.clear()
        for id, nama in self.cursor.fetchall():
            self.form.cmbPembayaran.addItem(nama, id)

    def load_penerima(self):
        self.cursor.execute("SELECT id_penerima, nama FROM penerima_zakat")
        self.form.cmbPenerima.clear()
        for id, nama in self.cursor.fetchall():
            self.form.cmbPenerima.addItem(nama, id)

    # === Hitung total ===
    def hitung_total(self):
        try:
            jumlah = int(self.form.jumlahEdit.text())
            orang = int(self.form.jumlahOrangEdit.text())
            hasil = jumlah * orang
            self.form.hasilEdit.setText(str(hasil))
        except ValueError:
            QMessageBox.warning(self, "Error", "Masukkan angka yang valid!")

    def simpan_data(self):
        id_hitungan = self.form.idHitunganEdit.text().strip()
        id_anggota = self.form.cmbPengurus.currentData()
        id_pembayaran = self.form.cmbPembayaran.currentData()
        id_penerima = self.form.cmbPenerima.currentData()
        tgl = self.form.tglHitungEdit.date().toString("yyyy-MM-dd")
        jumlah = self.form.jumlahEdit.text().strip()
        jumlah_orang = self.form.jumlahOrangEdit.text().strip()
        hasil = self.form.hasilEdit.text().strip()

        # ===================== VALIDASI =====================
        if id_hitungan == "":
            QMessageBox.warning(self, "Peringatan", "ID Hitungan tidak boleh kosong!")
            return
        elif id_anggota is None:
            QMessageBox.warning(self, "Peringatan", "Pengurus harus dipilih!")
            return
        elif id_pembayaran is None:
            QMessageBox.warning(self, "Peringatan", "Pembayar zakat harus dipilih!")
            return
        elif id_penerima is None:
            QMessageBox.warning(self, "Peringatan", "Penerima zakat harus dipilih!")
            return
        elif jumlah == "":
            QMessageBox.warning(self, "Peringatan", "Jumlah zakat tidak boleh kosong!")
            return
        elif not jumlah.isdigit():
            QMessageBox.warning(self, "Peringatan", "Jumlah zakat harus berupa angka!")
            return
        elif jumlah_orang == "":
            QMessageBox.warning(self, "Peringatan", "Jumlah orang tidak boleh kosong!")
            return
        elif not jumlah_orang.isdigit():
            QMessageBox.warning(self, "Peringatan", "Jumlah orang harus berupa angka!")
            return
        elif hasil == "":
            QMessageBox.warning(self, "Peringatan", "Klik tombol 'Hitung Total' untuk mendapatkan hasil!")
            return
        # =====================================================

        try:
            self.crud.simpanPerhitungan(
                id_hitungan, id_anggota, id_pembayaran, id_penerima, tgl,
                jumlah, jumlah_orang, hasil
            )
            QMessageBox.information(self, "Sukses", "Data perhitungan berhasil disimpan")
            self.tampil_data()
            self.bersihkan()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal menyimpan data: {e}")


    def ubah_data(self):
        id_hitungan = self.form.idHitunganEdit.text().strip()
        id_anggota = self.form.cmbPengurus.currentData()
        id_pembayaran = self.form.cmbPembayaran.currentData()
        id_penerima = self.form.cmbPenerima.currentData()
        tgl = self.form.tglHitungEdit.date().toString("yyyy-MM-dd")
        jumlah = self.form.jumlahEdit.text().strip()
        jumlah_orang = self.form.jumlahOrangEdit.text().strip()
        hasil = self.form.hasilEdit.text().strip()

        # ===================== VALIDASI =====================
        if id_hitungan == "":
            QMessageBox.warning(self, "Peringatan", "Pilih data perhitungan yang ingin diubah!")
            return
        elif id_anggota is None:
            QMessageBox.warning(self, "Peringatan", "Pengurus harus dipilih!")
            return
        elif id_pembayaran is None:
            QMessageBox.warning(self, "Peringatan", "Pembayar zakat harus dipilih!")
            return
        elif id_penerima is None:
            QMessageBox.warning(self, "Peringatan", "Penerima zakat harus dipilih!")
            return
        elif jumlah == "":
            QMessageBox.warning(self, "Peringatan", "Jumlah zakat tidak boleh kosong!")
            return
        elif not jumlah.isdigit():
            QMessageBox.warning(self, "Peringatan", "Jumlah zakat harus berupa angka!")
            return
        elif jumlah_orang == "":
            QMessageBox.warning(self, "Peringatan", "Jumlah orang tidak boleh kosong!")
            return
        elif not jumlah_orang.isdigit():
            QMessageBox.warning(self, "Peringatan", "Jumlah orang harus berupa angka!")
            return
        elif hasil == "":
            QMessageBox.warning(self, "Peringatan", "Klik tombol 'Hitung Total' untuk mendapatkan hasil!")
            return
        # =====================================================

        try:
            self.crud.ubahPerhitungan(
                id_hitungan, id_anggota, id_pembayaran, id_penerima, tgl,
                jumlah, jumlah_orang, hasil
            )
            QMessageBox.information(self, "Sukses", "Data perhitungan berhasil diubah")
            self.tampil_data()
            self.bersihkan()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal mengubah data: {e}")


    def hapus_data(self):
        id_hitungan = self.form.idHitunganEdit.text().strip()

        # ================ VALIDASI =================
        if id_hitungan == "":
            QMessageBox.warning(self, "Peringatan", "Pilih data perhitungan yang ingin dihapus!")
            return
        # ============================================

        konfirmasi = QMessageBox.question(
            self,
            "Konfirmasi Hapus",
            f"Apakah Anda yakin ingin menghapus data hitungan dengan ID '{id_hitungan}'?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if konfirmasi == QMessageBox.Yes:
            try:
                self.crud.hapusPerhitungan(id_hitungan)
                QMessageBox.information(self, "Sukses", "Data perhitungan berhasil dihapus")
                self.tampil_data()
                self.bersihkan()
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Gagal menghapus data: {e}")


    # === Tampil data ===
    def tampil_data(self):
        try:
            data = self.crud.tampil_perhitungan()
            tabel = self.form.tablePerhitungan
            tabel.setRowCount(0)
            tabel.setColumnCount(8)
            tabel.setHorizontalHeaderLabels([
                "ID Hitungan", "ID Anggota", "ID Pembayaran", "ID Penerima",
                "Tanggal", "Jumlah", "Jumlah Orang", "Hasil"
            ])
            for row_num, row_data in enumerate(data):
                tabel.insertRow(row_num)
                for col_num, value in enumerate(row_data):
                    tabel.setItem(row_num, col_num, QTableWidgetItem(str(value)))
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    # === Isi form dari tabel ===
    def isi_form_dari_tabel(self, row, column):
        tabel = self.form.tablePerhitungan
        self.form.idHitunganEdit.setText(tabel.item(row, 0).text())
        self.set_combobox(self.form.cmbPengurus, tabel.item(row, 1).text())
        self.set_combobox(self.form.cmbPembayaran, tabel.item(row, 2).text())
        self.set_combobox(self.form.cmbPenerima, tabel.item(row, 3).text())
        self.form.tglHitungEdit.setDate(QDate.fromString(tabel.item(row, 4).text(), "yyyy-MM-dd"))
        self.form.jumlahEdit.setText(tabel.item(row, 5).text())
        self.form.jumlahOrangEdit.setText(tabel.item(row, 6).text())
        self.form.hasilEdit.setText(tabel.item(row, 7).text())

    def set_combobox(self, combobox, value):
        index = combobox.findData(value)
        if index != -1:
            combobox.setCurrentIndex(index)

    # === Filter perhitungan ===
    def filter_perhitungan(self):
        try:
            cari = self.form.aksiCari.text()
            if not cari.strip():
                data = self.crud.tampil_perhitungan()
            else:
                data = self.crud.filter_perhitungan(cari)

            tabel = self.form.tablePerhitungan
            tabel.setRowCount(0)
            tabel.setColumnCount(8)
            tabel.setHorizontalHeaderLabels([
                "ID Hitungan", "ID Anggota", "ID Pembayaran", "ID Penerima",
                "Tanggal", "Jumlah", "Jumlah Orang", "Hasil"
            ])
            for row_num, row_data in enumerate(data):
                tabel.insertRow(row_num)
                for col_num, value in enumerate(row_data):
                    tabel.setItem(row_num, col_num, QTableWidgetItem(str(value)))
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    # === Bersihkan form ===
    def bersihkan(self):
        self.form.idHitunganEdit.clear()
        self.form.cmbPengurus.setCurrentIndex(-1)
        self.form.cmbPembayaran.setCurrentIndex(-1)
        self.form.cmbPenerima.setCurrentIndex(-1)
        self.form.tglHitungEdit.setDate(QDate.currentDate())
        self.form.jumlahEdit.clear()
        self.form.jumlahOrangEdit.clear()
        self.form.hasilEdit.clear()
