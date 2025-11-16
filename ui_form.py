# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QMainWindow, QMenu, QMenuBar,
    QSizePolicy, QStatusBar, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(518, 445)
        self.actionData_Pengurus = QAction(MainWindow)
        self.actionData_Pengurus.setObjectName(u"actionData_Pengurus")
        self.actionData_Pembayaran = QAction(MainWindow)
        self.actionData_Pembayaran.setObjectName(u"actionData_Pembayaran")
        self.actionData_Penerima = QAction(MainWindow)
        self.actionData_Penerima.setObjectName(u"actionData_Penerima")
        self.actionData_perhitungan_Zakat = QAction(MainWindow)
        self.actionData_perhitungan_Zakat.setObjectName(u"actionData_perhitungan_Zakat")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 518, 21))
        self.menuHalaman_Utama = QMenu(self.menubar)
        self.menuHalaman_Utama.setObjectName(u"menuHalaman_Utama")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuHalaman_Utama.menuAction())
        self.menuHalaman_Utama.addAction(self.actionData_Pengurus)
        self.menuHalaman_Utama.addAction(self.actionData_Pembayaran)
        self.menuHalaman_Utama.addAction(self.actionData_Penerima)
        self.menuHalaman_Utama.addAction(self.actionData_perhitungan_Zakat)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.actionData_Pengurus.setText(QCoreApplication.translate("MainWindow", u"Data Pengurus", None))
        self.actionData_Pembayaran.setText(QCoreApplication.translate("MainWindow", u"Data Pembayaran", None))
        self.actionData_Penerima.setText(QCoreApplication.translate("MainWindow", u"Data Penerima Zakat", None))
        self.actionData_perhitungan_Zakat.setText(QCoreApplication.translate("MainWindow", u"Data perhitungan Zakat", None))
        self.menuHalaman_Utama.setTitle(QCoreApplication.translate("MainWindow", u"Halaman Utama", None))
    # retranslateUi

