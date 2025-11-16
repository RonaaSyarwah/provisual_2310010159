# This Python file uses the following encoding: utf-8
import sys

from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from pengurus_masjid import pengurus_masjid
from pembayaran_zakat import pembayaran_zakat
from penerima_zakat import penerima_zakat
from perhitungan_zakat import perhitungan_zakat



class MainWindow(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        filenya = QFile('form.ui')
        filenya.open(QFile.ReadOnly)

        muatFile = QUiLoader()
        self.formMenu=muatFile.load(filenya,self)
        self.resize(self.formMenu.size())
        self.setMenuBar(self.formMenu.menuBar())
        self.formMenu.actionData_Pengurus.triggered.connect(self.bukaFormPengurus)
        self.formMenu.actionData_Pembayaran.triggered.connect(self.bukaFormPembayaran)
        self.formMenu.actionData_Penerima.triggered.connect(self.bukaFormPenerima)
        self.formMenu.actionData_perhitungan_Zakat.triggered.connect(self.bukaFormPerhitungan)


    def bukaFormPengurus(self):
        self.tampil = pengurus_masjid()
        self.tampil.show()

    def bukaFormPembayaran(self):
        self.tampil = pembayaran_zakat()
        self.tampil.show()

    def bukaFormPenerima(self):
        self.tampil = penerima_zakat()
        self.tampil.show()

    def bukaFormPerhitungan(self):
        self.tampil = perhitungan_zakat()
        self.tampil.show()



if __name__ == "__main__":
    app = QApplication(sys.argv)
    widget = MainWindow()
    widget.show()
    sys.exit(app.exec())


