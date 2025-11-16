# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form_pengurus_masjid.ui'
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
from PySide6.QtWidgets import (QApplication, QFormLayout, QHeaderView, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QTableWidget,
    QTableWidgetItem, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(531, 542)
        self.formLayoutWidget = QWidget(Form)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(30, 80, 441, 131))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.idAnggotaLabel = QLabel(self.formLayoutWidget)
        self.idAnggotaLabel.setObjectName(u"idAnggotaLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.idAnggotaLabel)

        self.idAnggotaEdit = QLineEdit(self.formLayoutWidget)
        self.idAnggotaEdit.setObjectName(u"idAnggotaEdit")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.idAnggotaEdit)

        self.namaLabel = QLabel(self.formLayoutWidget)
        self.namaLabel.setObjectName(u"namaLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.namaLabel)

        self.namaEdit = QLineEdit(self.formLayoutWidget)
        self.namaEdit.setObjectName(u"namaEdit")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.namaEdit)

        self.noHpLabel = QLabel(self.formLayoutWidget)
        self.noHpLabel.setObjectName(u"noHpLabel")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.noHpLabel)

        self.noHpEdit = QLineEdit(self.formLayoutWidget)
        self.noHpEdit.setObjectName(u"noHpEdit")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.noHpEdit)

        self.alamatLabel = QLabel(self.formLayoutWidget)
        self.alamatLabel.setObjectName(u"alamatLabel")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.alamatLabel)

        self.alamatEdit = QLineEdit(self.formLayoutWidget)
        self.alamatEdit.setObjectName(u"alamatEdit")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.alamatEdit)

        self.btnsimpan = QPushButton(Form)
        self.btnsimpan.setObjectName(u"btnsimpan")
        self.btnsimpan.setGeometry(QRect(210, 230, 80, 24))
        self.btnubah = QPushButton(Form)
        self.btnubah.setObjectName(u"btnubah")
        self.btnubah.setGeometry(QRect(300, 230, 80, 24))
        self.btnhapus = QPushButton(Form)
        self.btnhapus.setObjectName(u"btnhapus")
        self.btnhapus.setGeometry(QRect(390, 230, 80, 24))
        self.aksiCari = QLineEdit(Form)
        self.aksiCari.setObjectName(u"aksiCari")
        self.aksiCari.setGeometry(QRect(30, 230, 150, 24))
        self.tablePengurus = QTableWidget(Form)
        if (self.tablePengurus.columnCount() < 4):
            self.tablePengurus.setColumnCount(4)
        __qtablewidgetitem = QTableWidgetItem()
        self.tablePengurus.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tablePengurus.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tablePengurus.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tablePengurus.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        self.tablePengurus.setObjectName(u"tablePengurus")
        self.tablePengurus.setGeometry(QRect(30, 270, 441, 241))
        self.label = QLabel(Form)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(160, 30, 201, 20))
        font = QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.label.setFont(font)

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.idAnggotaLabel.setText(QCoreApplication.translate("Form", u"ID anggota", None))
        self.namaLabel.setText(QCoreApplication.translate("Form", u"Nama", None))
        self.noHpLabel.setText(QCoreApplication.translate("Form", u"No Hp", None))
        self.alamatLabel.setText(QCoreApplication.translate("Form", u"Alamat", None))
        self.btnsimpan.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.btnubah.setText(QCoreApplication.translate("Form", u"Ubah", None))
        self.btnhapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
        self.aksiCari.setPlaceholderText(QCoreApplication.translate("Form", u"Cari Nama...", None))
        ___qtablewidgetitem = self.tablePengurus.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"ID Anggota", None));
        ___qtablewidgetitem1 = self.tablePengurus.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"Nama", None));
        ___qtablewidgetitem2 = self.tablePengurus.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"No HP", None));
        ___qtablewidgetitem3 = self.tablePengurus.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"Alamat", None));
        self.label.setText(QCoreApplication.translate("Form", u"DATA PENGURUS MASJID", None))
    # retranslateUi

