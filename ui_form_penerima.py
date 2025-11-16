# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form_penerima.ui'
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
        Form.resize(614, 449)
        self.label = QLabel(Form)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(220, 20, 191, 16))
        font = QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.label.setFont(font)
        self.formLayoutWidget = QWidget(Form)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(20, 70, 571, 201))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.iDPeneimaLabel = QLabel(self.formLayoutWidget)
        self.iDPeneimaLabel.setObjectName(u"iDPeneimaLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.iDPeneimaLabel)

        self.idPenerimaEdit = QLineEdit(self.formLayoutWidget)
        self.idPenerimaEdit.setObjectName(u"idPenerimaEdit")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.idPenerimaEdit)

        self.namaLabel = QLabel(self.formLayoutWidget)
        self.namaLabel.setObjectName(u"namaLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.namaLabel)

        self.namaEdit = QLineEdit(self.formLayoutWidget)
        self.namaEdit.setObjectName(u"namaEdit")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.namaEdit)

        self.tanggalTerimaLabel = QLabel(self.formLayoutWidget)
        self.tanggalTerimaLabel.setObjectName(u"tanggalTerimaLabel")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.tanggalTerimaLabel)

        self.tglTerimaEdit = QDateEdit(self.formLayoutWidget)
        self.tglTerimaEdit.setObjectName(u"tglTerimaEdit")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.tglTerimaEdit)

        self.kategoriLabel = QLabel(self.formLayoutWidget)
        self.kategoriLabel.setObjectName(u"kategoriLabel")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.kategoriLabel)

        self.kategoriCombo = QComboBox(self.formLayoutWidget)
        self.kategoriCombo.addItem("")
        self.kategoriCombo.addItem("")
        self.kategoriCombo.addItem("")
        self.kategoriCombo.addItem("")
        self.kategoriCombo.addItem("")
        self.kategoriCombo.addItem("")
        self.kategoriCombo.addItem("")
        self.kategoriCombo.addItem("")
        self.kategoriCombo.addItem("")
        self.kategoriCombo.setObjectName(u"kategoriCombo")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.kategoriCombo)

        self.alamatLabel = QLabel(self.formLayoutWidget)
        self.alamatLabel.setObjectName(u"alamatLabel")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.alamatLabel)

        self.alamatEdit = QLineEdit(self.formLayoutWidget)
        self.alamatEdit.setObjectName(u"alamatEdit")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.alamatEdit)

        self.jumlahTerimaLabel = QLabel(self.formLayoutWidget)
        self.jumlahTerimaLabel.setObjectName(u"jumlahTerimaLabel")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.LabelRole, self.jumlahTerimaLabel)

        self.jmlhTerimaEdit = QLineEdit(self.formLayoutWidget)
        self.jmlhTerimaEdit.setObjectName(u"jmlhTerimaEdit")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.FieldRole, self.jmlhTerimaEdit)

        self.btnubah = QPushButton(Form)
        self.btnubah.setObjectName(u"btnubah")
        self.btnubah.setGeometry(QRect(420, 290, 80, 24))
        self.btnsimpan = QPushButton(Form)
        self.btnsimpan.setObjectName(u"btnsimpan")
        self.btnsimpan.setGeometry(QRect(320, 290, 80, 24))
        self.btnhapus = QPushButton(Form)
        self.btnhapus.setObjectName(u"btnhapus")
        self.btnhapus.setGeometry(QRect(510, 290, 80, 24))
        self.tablePenerima = QTableWidget(Form)
        self.tablePenerima.setObjectName(u"tablePenerima")
        self.tablePenerima.setGeometry(QRect(20, 330, 571, 192))
        self.aksiCari = QLineEdit(Form)
        self.aksiCari.setObjectName(u"aksiCari")
        self.aksiCari.setGeometry(QRect(20, 290, 171, 24))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.label.setText(QCoreApplication.translate("Form", u"DATA PENERIMA ZAKAT", None))
        self.iDPeneimaLabel.setText(QCoreApplication.translate("Form", u"ID Peneima", None))
        self.namaLabel.setText(QCoreApplication.translate("Form", u"Nama", None))
        self.tanggalTerimaLabel.setText(QCoreApplication.translate("Form", u"Tanggal Terima", None))
        self.kategoriLabel.setText(QCoreApplication.translate("Form", u"Kategori", None))
        self.kategoriCombo.setItemText(0, "")
        self.kategoriCombo.setItemText(1, QCoreApplication.translate("Form", u"Miskin", None))
        self.kategoriCombo.setItemText(2, QCoreApplication.translate("Form", u"Amil", None))
        self.kategoriCombo.setItemText(3, QCoreApplication.translate("Form", u"Muallaf", None))
        self.kategoriCombo.setItemText(4, QCoreApplication.translate("Form", u"Riqab\n"
"", None))
        self.kategoriCombo.setItemText(5, QCoreApplication.translate("Form", u"Fakir", None))
        self.kategoriCombo.setItemText(6, QCoreApplication.translate("Form", u"Gharim", None))
        self.kategoriCombo.setItemText(7, QCoreApplication.translate("Form", u"Fi Sabilillah", None))
        self.kategoriCombo.setItemText(8, QCoreApplication.translate("Form", u"Ibnu Sabil", None))

        self.alamatLabel.setText(QCoreApplication.translate("Form", u"Alamat", None))
        self.jumlahTerimaLabel.setText(QCoreApplication.translate("Form", u"Jumlah Terima", None))
        self.btnubah.setText(QCoreApplication.translate("Form", u"Ubah", None))
        self.btnsimpan.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.btnhapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
        self.aksiCari.setPlaceholderText(QCoreApplication.translate("Form", u"Cari perhitungan...", None))
    # retranslateUi

