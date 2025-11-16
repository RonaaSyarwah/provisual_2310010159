# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form_perhitungan.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QDateEdit, QFormLayout,
    QHeaderView, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QTableWidget, QTableWidgetItem, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(741, 682)
        self.formLayoutWidget = QWidget(Form)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(10, 60, 701, 267))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.iDHitunganLabel = QLabel(self.formLayoutWidget)
        self.iDHitunganLabel.setObjectName(u"iDHitunganLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.iDHitunganLabel)

        self.idHitunganEdit = QLineEdit(self.formLayoutWidget)
        self.idHitunganEdit.setObjectName(u"idHitunganEdit")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.idHitunganEdit)

        self.namaPengurusLabel = QLabel(self.formLayoutWidget)
        self.namaPengurusLabel.setObjectName(u"namaPengurusLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.namaPengurusLabel)

        self.cmbPengurus = QComboBox(self.formLayoutWidget)
        self.cmbPengurus.setObjectName(u"cmbPengurus")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.cmbPengurus)

        self.namaPembayaranLabel = QLabel(self.formLayoutWidget)
        self.namaPembayaranLabel.setObjectName(u"namaPembayaranLabel")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.namaPembayaranLabel)

        self.cmbPembayaran = QComboBox(self.formLayoutWidget)
        self.cmbPembayaran.setObjectName(u"cmbPembayaran")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.cmbPembayaran)

        self.namaPenerimaLabel = QLabel(self.formLayoutWidget)
        self.namaPenerimaLabel.setObjectName(u"namaPenerimaLabel")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.namaPenerimaLabel)

        self.cmbPenerima = QComboBox(self.formLayoutWidget)
        self.cmbPenerima.setObjectName(u"cmbPenerima")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.cmbPenerima)

        self.tanggalHitungLabel = QLabel(self.formLayoutWidget)
        self.tanggalHitungLabel.setObjectName(u"tanggalHitungLabel")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.tanggalHitungLabel)

        self.tglHitungEdit = QDateEdit(self.formLayoutWidget)
        self.tglHitungEdit.setObjectName(u"tglHitungEdit")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.tglHitungEdit)

        self.jumlahLabel = QLabel(self.formLayoutWidget)
        self.jumlahLabel.setObjectName(u"jumlahLabel")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.LabelRole, self.jumlahLabel)

        self.jumlahEdit = QLineEdit(self.formLayoutWidget)
        self.jumlahEdit.setObjectName(u"jumlahEdit")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.FieldRole, self.jumlahEdit)

        self.jumlahOrangLabel = QLabel(self.formLayoutWidget)
        self.jumlahOrangLabel.setObjectName(u"jumlahOrangLabel")

        self.formLayout.setWidget(6, QFormLayout.ItemRole.LabelRole, self.jumlahOrangLabel)

        self.jumlahOrangEdit = QLineEdit(self.formLayoutWidget)
        self.jumlahOrangEdit.setObjectName(u"jumlahOrangEdit")

        self.formLayout.setWidget(6, QFormLayout.ItemRole.FieldRole, self.jumlahOrangEdit)

        self.btnPrint = QPushButton(self.formLayoutWidget)
        self.btnPrint.setObjectName(u"btnPrint")

        self.formLayout.setWidget(7, QFormLayout.ItemRole.FieldRole, self.btnPrint)

        self.hasilLabel = QLabel(self.formLayoutWidget)
        self.hasilLabel.setObjectName(u"hasilLabel")

        self.formLayout.setWidget(8, QFormLayout.ItemRole.LabelRole, self.hasilLabel)

        self.hasilEdit = QLineEdit(self.formLayoutWidget)
        self.hasilEdit.setObjectName(u"hasilEdit")

        self.formLayout.setWidget(8, QFormLayout.ItemRole.FieldRole, self.hasilEdit)

        self.label = QLabel(Form)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(250, 20, 221, 31))
        font = QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.label.setFont(font)
        self.btnSimpan = QPushButton(Form)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(340, 340, 80, 24))
        self.btnUbah = QPushButton(Form)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(430, 340, 80, 24))
        self.btnHapus = QPushButton(Form)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(520, 340, 80, 24))
        self.btnPrint_ = QPushButton(Form)
        self.btnPrint_.setObjectName(u"btnPrint_")
        self.btnPrint_.setGeometry(QRect(610, 340, 80, 24))
        self.aksiCari = QLineEdit(Form)
        self.aksiCari.setObjectName(u"aksiCari")
        self.aksiCari.setGeometry(QRect(10, 370, 711, 24))
        self.tablePerhitungan = QTableWidget(Form)
        self.tablePerhitungan.setObjectName(u"tablePerhitungan")
        self.tablePerhitungan.setGeometry(QRect(10, 400, 711, 271))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.iDHitunganLabel.setText(QCoreApplication.translate("Form", u"ID Hitungan", None))
        self.namaPengurusLabel.setText(QCoreApplication.translate("Form", u"Nama Pengurus", None))
        self.namaPembayaranLabel.setText(QCoreApplication.translate("Form", u"Nama Pembayaran", None))
        self.namaPenerimaLabel.setText(QCoreApplication.translate("Form", u"Nama Penerima", None))
        self.tanggalHitungLabel.setText(QCoreApplication.translate("Form", u"Tanggal Hitung", None))
        self.jumlahLabel.setText(QCoreApplication.translate("Form", u"Jumlah", None))
        self.jumlahOrangLabel.setText(QCoreApplication.translate("Form", u"Jumlah Orang", None))
        self.btnPrint.setText(QCoreApplication.translate("Form", u"Hitung", None))
        self.hasilLabel.setText(QCoreApplication.translate("Form", u"Hasil", None))
        self.label.setText(QCoreApplication.translate("Form", u"DATA PERHITUNGAN ZAKAT", None))
        self.btnSimpan.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.btnUbah.setText(QCoreApplication.translate("Form", u"Ubah", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
        self.btnPrint_.setText(QCoreApplication.translate("Form", u"Print", None))
        self.aksiCari.setPlaceholderText(QCoreApplication.translate("Form", u"Cari perhitungan...", None))
    # retranslateUi

