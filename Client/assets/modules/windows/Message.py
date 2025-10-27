from PyQt5 import QtCore, QtGui, QtWidgets
import datetime, time

class Message_Window():

    def __init__(self, client):

        self.username = client.get_username()
        self.active = True
        self.recipient = None
        self.contacts = {}
        self.new_contacts = []
        self.error_reset_timer = 0

        self.MainWindow = QtWidgets.QMainWindow()
        self.setupUi(client)
        self.update(client, True)
        self.MainWindow.show()

    def setupUi(self, client):

        self.MainWindow.setObjectName("MainWindow")
        self.MainWindow.resize(1000, 750)
        self.centralwidget = QtWidgets.QWidget(self.MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        font = QtGui.QFont()
        font.setPointSize(12)
        font.setBold(False)
        font.setItalic(False)
        font.setWeight(50)

        self.quitButton = QtWidgets.QPushButton(self.centralwidget)
        self.quitButton.setGeometry(QtCore.QRect(650, 640, 341, 61))
        self.quitButton.setFont(font)
        self.quitButton.setObjectName("quitButton")
        self.quitButton.clicked.connect(self.MainWindow.close)

        self.addButton = QtWidgets.QPushButton(self.centralwidget)
        self.addButton.setGeometry(QtCore.QRect(261, 19, 21, 21))
        self.addButton.setObjectName("addButton")
        self.addButton.clicked.connect(lambda: self.friend(client, "add"))

        palette = QtGui.QPalette()
        brush = QtGui.QBrush(QtGui.QColor(255, 0, 0))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Active, QtGui.QPalette.WindowText, brush)
        brush = QtGui.QBrush(QtGui.QColor(255, 0, 0))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Inactive, QtGui.QPalette.WindowText, brush)
        brush = QtGui.QBrush(QtGui.QColor(120, 120, 120))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Disabled, QtGui.QPalette.WindowText, brush)

        self.contact_error_label = QtWidgets.QLabel(self.centralwidget)
        self.contact_error_label.setGeometry(QtCore.QRect(90, 0, 191, 21))
        self.contact_error_label.setPalette(palette)
        self.contact_error_label.setLayoutDirection(QtCore.Qt.LeftToRight)
        self.contact_error_label.setAlignment(QtCore.Qt.AlignRight|QtCore.Qt.AlignTrailing|QtCore.Qt.AlignVCenter)
        self.contact_error_label.setObjectName("contact_error_label")

        self.user_error_label = QtWidgets.QLabel(self.centralwidget)
        self.user_error_label.setGeometry(QtCore.QRect(660, 0, 331, 21))
        self.user_error_label.setPalette(palette)
        self.user_error_label.setLayoutDirection(QtCore.Qt.LeftToRight)
        self.user_error_label.setAlignment(QtCore.Qt.AlignRight|QtCore.Qt.AlignTrailing|QtCore.Qt.AlignVCenter)
        self.user_error_label.setObjectName("user_error_label")

        palette = QtGui.QPalette()
        brush = QtGui.QBrush(QtGui.QColor(0, 170, 0))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Active, QtGui.QPalette.ButtonText, brush)
        brush = QtGui.QBrush(QtGui.QColor(0, 170, 0))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Inactive, QtGui.QPalette.ButtonText, brush)
        brush = QtGui.QBrush(QtGui.QColor(120, 120, 120))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Disabled, QtGui.QPalette.ButtonText, brush)

        font = QtGui.QFont()
        font.setPointSize(12)
        font.setBold(True)
        font.setWeight(75)

        self.saveButton = QtWidgets.QPushButton(self.centralwidget)
        self.saveButton.setGeometry(QtCore.QRect(290, 640, 341, 61))
        self.saveButton.setPalette(palette)
        self.saveButton.setFont(font)
        self.saveButton.setObjectName("saveButton")
        self.saveButton.clicked.connect(self.save)


        self.textEdit = QtWidgets.QTextEdit(self.centralwidget)
        self.textEdit.setGeometry(QtCore.QRect(290, 519, 701, 40))
        self.textEdit.setObjectName("textEdit")

        palette = QtGui.QPalette()
        brush = QtGui.QBrush(QtGui.QColor(255, 0, 0))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Active, QtGui.QPalette.ButtonText, brush)
        brush = QtGui.QBrush(QtGui.QColor(255, 0, 0))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Inactive, QtGui.QPalette.ButtonText, brush)
        brush = QtGui.QBrush(QtGui.QColor(120, 120, 120))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Disabled, QtGui.QPalette.ButtonText, brush)

        font = QtGui.QFont()
        font.setPointSize(12)
        font.setBold(True)
        font.setWeight(75)

        self.blockButton = QtWidgets.QPushButton(self.centralwidget)
        self.blockButton.setGeometry(QtCore.QRect(650, 570, 341, 61))
        self.blockButton.setPalette(palette)
        self.blockButton.setFont(font)
        self.blockButton.setObjectName("blockButton")
        self.blockButton.clicked.connect(lambda: self.friend(client, "block"))

        self.contact_input = QtWidgets.QLineEdit(self.centralwidget)
        self.contact_input.setGeometry(QtCore.QRect(1, 19, 260, 21))
        self.contact_input.setInputMask("")
        self.contact_input.setText("")
        self.contact_input.setDragEnabled(False)
        self.contact_input.setObjectName("contact_input")

        self.sendButton = QtWidgets.QPushButton(self.centralwidget)
        self.sendButton.setGeometry(QtCore.QRect(290, 570, 341, 61))
        self.sendButton.setFont(font)
        self.sendButton.setObjectName("sendButton")
        self.sendButton.clicked.connect(lambda: self.message(client))

        self.textBrowser = QtWidgets.QTextBrowser(self.centralwidget)
        self.textBrowser.setGeometry(QtCore.QRect(290, 20, 701, 500))
        self.textBrowser.setObjectName("textBrowser")

        self.scrollArea = QtWidgets.QScrollArea(self.centralwidget)
        self.scrollArea.setGeometry(QtCore.QRect(1, 40, 281, 661))
        self.scrollArea.setVerticalScrollBarPolicy(QtCore.Qt.ScrollBarAsNeeded)
        self.scrollArea.setSizeAdjustPolicy(QtWidgets.QAbstractScrollArea.AdjustIgnored)
        self.scrollArea.setWidgetResizable(True)
        self.scrollArea.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignVCenter)
        self.scrollArea.setObjectName("scrollArea")

        self.scrollAreaWidgetContents = QtWidgets.QWidget()
        self.scrollAreaWidgetContents.setGeometry(QtCore.QRect(0, 0, 279, 659))
        self.scrollAreaWidgetContents.setObjectName("scrollAreaWidgetContents")

        self.verticalLayout = QtWidgets.QVBoxLayout(self.scrollAreaWidgetContents)
        self.verticalLayout.setObjectName("verticalLayout")

        self.scrollArea.setWidget(self.scrollAreaWidgetContents)

        font = QtGui.QFont()
        font.setFamily("Arial Black")
        font.setPointSize(12)
        font.setBold(True)
        font.setWeight(75)

        self.contact_label = QtWidgets.QLabel(self.centralwidget)
        self.contact_label.setGeometry(QtCore.QRect(1, 0, 81, 21))
        self.contact_label.setFont(font)
        self.contact_label.setObjectName("contact_label")

        self.user_label = QtWidgets.QLabel(self.centralwidget)
        self.user_label.setGeometry(QtCore.QRect(290, 0, 361, 21))
        self.user_label.setFont(font)
        self.user_label.setObjectName("user_label")

        self.MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QtWidgets.QStatusBar(self.MainWindow)
        self.statusbar.setObjectName("statusbar")
        self.MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi()
        QtCore.QMetaObject.connectSlotsByName(self.MainWindow)

    def retranslateUi(self):
        _translate = QtCore.QCoreApplication.translate
        self.MainWindow.setWindowTitle(_translate("MainWindow", f"PyMessenger - {self.username}"))
        self.quitButton.setText(_translate("MainWindow", "Quit"))
        self.addButton.setText(_translate("MainWindow", "+"))
        self.contact_error_label.setText(_translate("MainWindow", ""))
        self.saveButton.setText(_translate("MainWindow", "Save"))
        self.user_error_label.setText(_translate("MainWindow", ""))
        self.blockButton.setText(_translate("MainWindow", "Block"))
        self.contact_input.setPlaceholderText(_translate("MainWindow", "Add contact..."))
        self.sendButton.setText(_translate("MainWindow", "Send"))
        self.textBrowser.setText(_translate("MainWindow", ""))
        self.contact_label.setText(_translate("MainWindow", "Contacts"))
        self.user_label.setText(_translate("MainWindow", "User"))

    def generate_palete(self, red, green, blue):
        palette = QtGui.QPalette()
        brush = QtGui.QBrush(QtGui.QColor(red, green, blue))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Active, QtGui.QPalette.WindowText, brush)
        brush = QtGui.QBrush(QtGui.QColor(red, green, blue))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Inactive, QtGui.QPalette.WindowText, brush)
        brush = QtGui.QBrush(QtGui.QColor(red, green, blue))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Disabled, QtGui.QPalette.WindowText, brush)
        brush = QtGui.QBrush(QtGui.QColor(red, green, blue))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Active, QtGui.QPalette.ButtonText, brush)
        brush = QtGui.QBrush(QtGui.QColor(red, green, blue))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Inactive, QtGui.QPalette.ButtonText, brush)
        brush = QtGui.QBrush(QtGui.QColor(red, green, blue))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Disabled, QtGui.QPalette.ButtonText, brush)
        return palette

    def validate(self, client, contact, action):
        if contact == None:
            return 'none_target'
        elif self.username == contact:
            return 'self_target'
        elif len(contact) < 8 or len(contact) > 22:
            return 'username_length'
        elif contact in self.contacts and action == "add":
            return 'redundant_target'
        elif contact not in self.contacts and action == "block":
            return 'unknown_target'
        else:
            return client.post("FRIEND", [contact, action])

    def set_error(self, error):
        self.error_reset_timer = 5
        match error:
            case 'added_user':
                self.contact_error_label.setText("User successfully added.")
            case 'added_contacts':
                self.contact_error_label.setText("New users have been added.")
            case 'blocked_user':
                self.contact_error_label.setText("User successfully blocked.")
            case 'saved_conversation':
                self.user_error_label.setText("Saved conversation.")
            case 'none_target':
                self.user_error_label.setText("Select a valid user.")
            case 'invalid_self':
                self.user_error_label.setText("You are not logged in.")
            case 'username_length':
                self.contact_error_label.setText("Invalid username.")
            case 'redundant_target':
                self.contact_error_label.setText("You have already added this user.")
            case 'unknown_target':
                self.contact_error_label.setText("You do not have a contact with this username.")
            case 'self_target':
                self.contact_error_label.setText("You cannot add yourself.")
            case 'invalid_target':
                self.contact_error_label.setText("This user does not exist.")
            case 'blocked_target':
                self.contact_error_label.setText("This user has blocked you.")

    def reset_error(self):
        if self.error_reset_timer >= 0:
            self.error_reset_timer -= 1
        if self.error_reset_timer == 0:
            self.user_error_label.clear()
            self.contact_error_label.clear()


    def friend(self, client, action):
        match action:
            case "add":
                if len(self.new_contacts) > 0:
                    palette = self.generate_palete(0,0,0)
                    self.addButton.setPalette(palette)
                    for contact in self.new_contacts:
                        self.new_contacts.remove(contact)
                        self.generate_contact(contact)
                        self.contacts[contact]["button"].setText(f"*** {contact} ***")
                    validation = "added_contacts"
                else:
                    contact = self.contact_input.text()
                    validation = self.validate(client, contact, "add")
                    if validation is True:
                        self.add_contact(contact, True)
                        self.select_contact(contact)
                        validation = "added_user"
            case "block":
                contact = self.recipient
                validation = self.validate(client, contact, "block")
                if validation is True:
                    self.remove_contact(contact)
                    self.recipient = None
                    validation = "blocked_user"

        self.set_error(validation)

    def add_contact(self, contact, full):
        self.contacts[contact] = {"online": False, "text": "", "button": None}
        if full:
            self.generate_contact(contact)
        else:
            self.new_contacts.append(contact)

    def generate_contact(self, contact):
        _translate = QtCore.QCoreApplication.translate
        palette = self.generate_palete(170,0,0)
        contactButton = QtWidgets.QPushButton(self.centralwidget)
        contactButton.setObjectName(contact)
        contactButton.setText(_translate("MainWindow", contact))
        contactButton.clicked.connect(lambda: self.select_contact(contact))
        contactButton.setPalette(palette)
        self.verticalLayout.addWidget(contactButton)
        self.contacts[contact]["button"] = contactButton

    def remove_contact(self, contact):
        self.contacts[contact]["button"].deleteLater()
        self.contacts.pop(contact)

    def select_contact(self, contact):
        if contact != self.recipient:
            self.recipient = contact
            self.user_label.setText(self.recipient)
            self.refresh_contact(True)

    def refresh_contact(self, full):
        if self.recipient != None:
            if self.contacts[self.recipient]["online"] is True:
                palette = self.generate_palete(0,170,0)
            else:
                palette = self.generate_palete(170,0,0)
            self.user_label.setPalette(palette)

            if full:
                self.contacts[self.recipient]["button"].setText(self.recipient)
                text = self.contacts[self.recipient]["text"]
                self.textBrowser.setText(text)

    def update(self, client, full):
        
        data = False
        while data is False:
            data = client.post("UPDATE", [full])

        if type(data) == str:
            self.set_error(data)
        else:
            if full:
                for contact in data["contacts"]:
                    self.add_contact(contact, True)

            for message in data["messages"]:
                sender = message[0]
                if sender not in self.contacts:
                    self.add_contact(sender, False)
                    palette = self.generate_palete(0,170,0)
                    self.addButton.setPalette(palette)
                new_text = f"{sender}: {message[1]}\n"
                self.contacts[sender]["text"] += new_text + "\n"
                if sender == self.recipient:
                    self.textBrowser.append(new_text)
                elif self.contacts[sender]["button"] != None:
                    self.contacts[sender]["button"].setText(f"*** {sender} ***")

            for contact in self.contacts:
                if contact in data["online"]:
                    self.contacts[contact]["online"] = True
                    palette = self.generate_palete(0,170,0)
                else:
                    self.contacts[contact]["online"] = False
                    palette = self.generate_palete(170,0,0)
                if self.contacts[contact]["button"] != None:
                    self.contacts[contact]["button"].setPalette(palette)
            
            self.refresh_contact(False)

    def update_thread(self, client):
        try:
            self.update(client, False)
            self.reset_error()
            return True
        except:
            return False

    def message(self, client):
        text = self.textEdit.toPlainText()
        if self.recipient != None and text != "":
            msg = f"[{str(datetime.datetime.now())[0:19]}]\n{text}"
            validation = client.post("MESSAGE", [self.recipient, msg])
            if validation is True:
                lmsg = f"Me: {msg}\n"
                self.textEdit.setPlainText("")
                self.contacts[self.recipient]["text"] += lmsg + "\n"
                self.textBrowser.append(lmsg)
            else:
                self.set_error(validation)


    def save(self):
        if self.recipient != None:
            text = self.contacts[self.recipient]["text"]
            dir = f"Client/assets/conversations/{self.recipient}.txt"
            f = open(dir, "w")
            f.write(text)
            f.close()
            self.set_error("saved_conversation")
