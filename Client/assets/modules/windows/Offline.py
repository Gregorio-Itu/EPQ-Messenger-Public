from PyQt5 import QtCore, QtGui, QtWidgets


class Offline_Window():

    def __init__(self, client):

        self.MainWindow = QtWidgets.QMainWindow()
        self.setupUi(client)
        self.MainWindow.show()

    def setupUi(self, client):
        self.MainWindow.setObjectName("MainWindow")
        self.MainWindow.resize(361, 171)
        
        self.centralwidget = QtWidgets.QWidget(self.MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        font = QtGui.QFont()
        font.setFamily("Arial Black")
        font.setPointSize(20)

        palette = QtGui.QPalette()
        brush = QtGui.QBrush(QtGui.QColor(255, 0, 0))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Active, QtGui.QPalette.WindowText, brush)

        self.Header = QtWidgets.QLabel(self.centralwidget)
        self.Header.setGeometry(QtCore.QRect(10, 0, 341, 41))
        self.Header.setPalette(palette)
        self.Header.setFont(font)
        self.Header.setAlignment(QtCore.Qt.AlignCenter)
        self.Header.setObjectName("Header")

        self.connectButton = QtWidgets.QPushButton(self.centralwidget)
        self.connectButton.setGeometry(QtCore.QRect(80, 90, 201, 41))
        self.connectButton.setObjectName("connectButton")
        self.connectButton.clicked.connect(lambda: self.reconnect(client))

        self.connect_label = QtWidgets.QLabel(self.centralwidget)
        self.connect_label.setGeometry(QtCore.QRect(80, 70, 191, 20))
        self.connect_label.setPalette(palette)
        self.connect_label.setObjectName("connect_label")
        
        self.MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi()
        QtCore.QMetaObject.connectSlotsByName(self.MainWindow)

    def retranslateUi(self):
        _translate = QtCore.QCoreApplication.translate
        self.MainWindow.setWindowTitle(_translate("MainWindow", "PyMessenger"))
        self.connectButton.setText(_translate("MainWindow", "Reconnect"))
        self.Header.setText(_translate("MainWindow", "PyMessenger is offline"))
        self.connect_label.setText(_translate("MainWindow", ""))

    def reconnect(self, client):
        self.connect_label.setText("...")
        if client.attempt_connect():
            self.MainWindow.close()
            client.set_window("LOGIN")
        else:
            self.connect_label.setText("Reconnect failed!")
