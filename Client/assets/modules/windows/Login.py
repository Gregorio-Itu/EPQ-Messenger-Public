from PyQt5 import QtCore, QtGui, QtWidgets

class Login_Window():

    def __init__(self, client):

        self.state = 'LOGIN'

        self.MainWindow = QtWidgets.QMainWindow()
        self.setupUi(client)
        self.MainWindow.show()
        
    def setupUi(self, client):

        self.MainWindow.setObjectName("MainWindow")
        self.MainWindow.resize(421, 630)

        self.centralwidget = QtWidgets.QWidget(self.MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        self.Image = QtWidgets.QLabel(self.centralwidget)
        self.Image.setGeometry(QtCore.QRect(10, 60, 401, 271))
        self.Image.setPixmap(QtGui.QPixmap("Client/assets/images/Mail.png"))
        self.Image.setObjectName("Image")

        font = QtGui.QFont()
        font.setFamily("Arial Black")
        font.setPointSize(20)

        self.Header = QtWidgets.QLabel(self.centralwidget)
        self.Header.setGeometry(QtCore.QRect(10, 0, 401, 61))
        self.Header.setFont(font)
        self.Header.setLayoutDirection(QtCore.Qt.LeftToRight)
        self.Header.setAlignment(QtCore.Qt.AlignCenter)
        self.Header.setObjectName("Header")

        font = QtGui.QFont()
        font.setPointSize(12)

        self.main_frame = QtWidgets.QFrame(self.centralwidget)
        self.main_frame.setGeometry(QtCore.QRect(10, 340, 401, 261))
        self.main_frame.setFont(font)
        self.main_frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.main_frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.main_frame.setObjectName("main_frame")

        self.loginButton = QtWidgets.QRadioButton(self.main_frame)
        self.loginButton.setGeometry(QtCore.QRect(80, 10, 61, 21))
        self.loginButton.setChecked(True)
        self.loginButton.setObjectName("loginButton")
        self.loginButton.toggled.connect(self.login)

        self.registerButton = QtWidgets.QRadioButton(self.main_frame)
        self.registerButton.setGeometry(QtCore.QRect(240, 10, 81, 21))
        self.registerButton.setObjectName("registerButton")
        self.registerButton.toggled.connect(self.register)

        self.username_label = QtWidgets.QLabel(self.main_frame)
        self.username_label.setGeometry(QtCore.QRect(0, 50, 81, 21))
        self.username_label.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignVCenter)
        self.username_label.setObjectName("username_label")

        self.username_input = QtWidgets.QLineEdit(self.main_frame)
        self.username_input.setGeometry(QtCore.QRect(0, 70, 401, 21))
        self.username_input.setObjectName("username_input")

        self.password_label = QtWidgets.QLabel(self.main_frame)
        self.password_label.setGeometry(QtCore.QRect(0, 100, 81, 21))
        self.password_label.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignVCenter)
        self.password_label.setObjectName("password_label")

        self.password_input = QtWidgets.QLineEdit(self.main_frame)
        self.password_input.setGeometry(QtCore.QRect(0, 120, 401, 21))
        self.password_input.setEchoMode(QtWidgets.QLineEdit.Password)
        self.password_input.setObjectName("password_input")

        self.repeat_password_label = QtWidgets.QLabel(self.main_frame)
        self.repeat_password_label.setGeometry(QtCore.QRect(0, 150, 131, 21))
        self.repeat_password_label.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignVCenter)
        self.repeat_password_label.setObjectName("repeat_password_label")

        self.repeat_password_input = QtWidgets.QLineEdit(self.main_frame)
        self.repeat_password_input.setGeometry(QtCore.QRect(0, 170, 401, 21))
        self.repeat_password_input.setEchoMode(QtWidgets.QLineEdit.Password)
        self.repeat_password_input.setObjectName("repeat_password_input")

        self.submitButton = QtWidgets.QPushButton(self.main_frame)
        self.submitButton.setGeometry(QtCore.QRect(0, 220, 191, 41))
        self.submitButton.setObjectName("submitButton")
        self.submitButton.clicked.connect(lambda: self.submit(client))

        self.cancelButton = QtWidgets.QPushButton(self.main_frame)
        self.cancelButton.setGeometry(QtCore.QRect(210, 220, 191, 41))
        self.cancelButton.setObjectName("cancelButton")
        self.cancelButton.clicked.connect(self.MainWindow.close)
        
        palette = QtGui.QPalette()
        brush = QtGui.QBrush(QtGui.QColor(255, 0, 0))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Active, QtGui.QPalette.WindowText, brush)

        font = QtGui.QFont()
        font.setPointSize(8)
        font.setBold(False)
        font.setWeight(50)

        self.error_frame = QtWidgets.QFrame(self.centralwidget)
        self.error_frame.setGeometry(QtCore.QRect(10, 380, 401, 131))        
        self.error_frame.setPalette(palette)
        self.error_frame.setFont(font)
        self.error_frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.error_frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.error_frame.setObjectName("error_frame")

        self.username_error_label = QtWidgets.QLabel(self.error_frame)
        self.username_error_label.setGeometry(QtCore.QRect(0, 10, 401, 21))
        self.username_error_label.setAcceptDrops(False)
        self.username_error_label.setAlignment(QtCore.Qt.AlignRight|QtCore.Qt.AlignLeading|QtCore.Qt.AlignVCenter)
        self.username_error_label.setObjectName("username_error_label")

        self.password_error_label = QtWidgets.QLabel(self.error_frame)
        self.password_error_label.setGeometry(QtCore.QRect(0, 60, 401, 21))
        self.password_error_label.setAlignment(QtCore.Qt.AlignRight|QtCore.Qt.AlignLeading|QtCore.Qt.AlignVCenter)
        self.password_error_label.setObjectName("password_error_label")

        self.repeat_password_error_label = QtWidgets.QLabel(self.error_frame)
        self.repeat_password_error_label.setGeometry(QtCore.QRect(0, 110, 401, 21))
        self.repeat_password_error_label.setAlignment(QtCore.Qt.AlignRight|QtCore.Qt.AlignLeading|QtCore.Qt.AlignVCenter)
        self.repeat_password_error_label.setObjectName("repeat_password_error_label")

        self.error_frame.raise_()
        self.main_frame.raise_()
        self.Image.raise_()
        self.Header.raise_()

        self.MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QtWidgets.QStatusBar(self.MainWindow)
        self.statusbar.setObjectName("statusbar")
        self.MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi()
        QtCore.QMetaObject.connectSlotsByName(self.MainWindow)

    def retranslateUi(self):
        
        _translate = QtCore.QCoreApplication.translate
        self.MainWindow.setWindowTitle(_translate("MainWindow", "PyMessenger"))
        self.Header.setText(_translate("MainWindow", "Welcome to PyMessenger!"))
        self.username_error_label.setText(_translate("MainWindow", ""))
        self.password_error_label.setText(_translate("MainWindow", ""))
        self.repeat_password_error_label.setText(_translate("MainWindow", ""))
        self.loginButton.setText(_translate("MainWindow", "Login"))
        self.registerButton.setText(_translate("MainWindow", "Register"))
        self.username_label.setText(_translate("MainWindow", "Username"))
        self.password_label.setText(_translate("MainWindow", "Password"))
        self.repeat_password_label.setText(_translate("MainWindow", "Repeat Password"))
        self.submitButton.setText(_translate("MainWindow", "Submit"))
        self.cancelButton.setText(_translate("MainWindow", "Cancel"))

        self.repeat_password_visibility(True)

    def repeat_password_visibility(self, hide):
        self.repeat_password_label.setHidden(hide)
        self.repeat_password_input.setHidden(hide)
        self.repeat_password_error_label.setHidden(hide)

    def login(self):
        self.state = 'LOGIN'
        self.repeat_password_visibility(True)

    def register(self):
        self.state = 'REGISTER'
        self.repeat_password_visibility(False)

    def reset_error(self):
        self.username_error_label.clear()
        self.password_error_label.clear()
        self.repeat_password_error_label.clear()

    def set_error(self, error):
        match error:
            case 'username_length':
                self.username_error_label.setText("Username must be between 8 and 22 characters long.")
            case 'password_length':
                self.password_error_label.setText("Password must be between 8 and 22 characters long.")
            case 'repeat_password':
                self.repeat_password_error_label.setText("Password does not match.")
            case 'username_taken':
                self.username_error_label.setText("Username is already taken.")
            case 'invalid_username':
                self.username_error_label.setText("User does not exist.")
            case 'invalid_password':
                self.username_error_label.setText("Password is incorrect.")
            case 'invalid_session':
                self.username_error_label.setText("This user is currently logged in.")

    def validate(self, client, username, password, repeat_password):
        if len(username) < 8 or len(username) > 22: 
            return 'username_length'
        elif len(password) < 8 or len(password) > 22: 
            return 'password_length'
        elif password != repeat_password and self.state == 'REGISTER':
            return 'repeat_password'
        else:
            return client.post(self.state, [username, password])
        
    def submit(self, client):
        self.reset_error()
        username = self.username_input.text()
        password = self.password_input.text()
        repeat_password = self.repeat_password_input.text()
        validation = self.validate(client, username, password, repeat_password)
        if validation is True:
            client.set_username(username)
            self.MainWindow.close()
            client.set_window("MAIN")
        else:
            self.set_error(validation)
