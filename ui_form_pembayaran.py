# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form_pembayaran.ui'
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
from PySide6.QtWidgets import (QApplication, QDateEdit, QFormLayout, QHeaderView,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QTableWidget, QTableWidgetItem, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(735, 549)
        self.formLayoutWidget = QWidget(Form)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(20, 60, 701, 221))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.iDPembayaranLabel = QLabel(self.formLayoutWidget)
        self.iDPembayaranLabel.setObjectName(u"iDPembayaranLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.iDPembayaranLabel)

        self.idPembayaranEdit = QLineEdit(self.formLayoutWidget)
        self.idPembayaranEdit.setObjectName(u"idPembayaranEdit")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.idPembayaranEdit)

        self.namaLabel = QLabel(self.formLayoutWidget)
        self.namaLabel.setObjectName(u"namaLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.namaLabel)

        self.namaEdit = QLineEdit(self.formLayoutWidget)
        self.namaEdit.setObjectName(u"namaEdit")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.namaEdit)

        self.tanggalBayarLabel = QLabel(self.formLayoutWidget)
        self.tanggalBayarLabel.setObjectName(u"tanggalBayarLabel")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.tanggalBayarLabel)

        self.tglBayarEdit = QDateEdit(self.formLayoutWidget)
        self.tglBayarEdit.setObjectName(u"tglBayarEdit")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.tglBayarEdit)

        self.jenisZakatLabel = QLabel(self.formLayoutWidget)
        self.jenisZakatLabel.setObjectName(u"jenisZakatLabel")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.jenisZakatLabel)

        self.jenisZakatEdit = QLineEdit(self.formLayoutWidget)
        self.jenisZakatEdit.setObjectName(u"jenisZakatEdit")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.jenisZakatEdit)

        self.noHPLabel = QLabel(self.formLayoutWidget)
        self.noHPLabel.setObjectName(u"noHPLabel")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.noHPLabel)

        self.noHpEdit = QLineEdit(self.formLayoutWidget)
        self.noHpEdit.setObjectName(u"noHpEdit")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.noHpEdit)

        self.alamatLabel = QLabel(self.formLayoutWidget)
        self.alamatLabel.setObjectName(u"alamatLabel")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.LabelRole, self.alamatLabel)

        self.alamatEdit = QLineEdit(self.formLayoutWidget)
        self.alamatEdit.setObjectName(u"alamatEdit")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.FieldRole, self.alamatEdit)

        self.jumlahBayarLabel = QLabel(self.formLayoutWidget)
        self.jumlahBayarLabel.setObjectName(u"jumlahBayarLabel")

        self.formLayout.setWidget(6, QFormLayout.ItemRole.LabelRole, self.jumlahBayarLabel)

        self.jumlahBayarEdit = QLineEdit(self.formLayoutWidget)
        self.jumlahBayarEdit.setObjectName(u"jumlahBayarEdit")

        self.formLayout.setWidget(6, QFormLayout.ItemRole.FieldRole, self.jumlahBayarEdit)

        self.label = QLabel(Form)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(220, 20, 261, 20))
        font = QFont()
        font.setPointSize(14)
        font.setBold(True)
        self.label.setFont(font)
        self.btnSimpan = QPushButton(Form)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(450, 290, 80, 24))
        self.btnUbah = QPushButton(Form)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(550, 290, 80, 24))
        self.btnHapus = QPushButton(Form)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(640, 290, 81, 21))
        self.editCari = QLineEdit(Form)
        self.editCari.setObjectName(u"editCari")
        self.editCari.setGeometry(QRect(20, 290, 180, 24))
        self.tablePembayaran = QTableWidget(Form)
        self.tablePembayaran.setObjectName(u"tablePembayaran")
        self.tablePembayaran.setGeometry(QRect(20, 330, 701, 192))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.iDPembayaranLabel.setText(QCoreApplication.translate("Form", u"ID Pembayaran", None))
        self.namaLabel.setText(QCoreApplication.translate("Form", u"Nama", None))
        self.tanggalBayarLabel.setText(QCoreApplication.translate("Form", u"Tanggal Bayar", None))
        self.jenisZakatLabel.setText(QCoreApplication.translate("Form", u"Jenis Zakat", None))
        self.noHPLabel.setText(QCoreApplication.translate("Form", u"No HP", None))
        self.alamatLabel.setText(QCoreApplication.translate("Form", u"Alamat", None))
        self.jumlahBayarLabel.setText(QCoreApplication.translate("Form", u"Jumlah Bayar", None))
        self.label.setText(QCoreApplication.translate("Form", u"DATA PEMBAYARAN ZAKAT", None))
        self.btnSimpan.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.btnUbah.setText(QCoreApplication.translate("Form", u"Ubah", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
        self.editCari.setPlaceholderText(QCoreApplication.translate("Form", u"Cari nama...", None))
    # retranslateUi

