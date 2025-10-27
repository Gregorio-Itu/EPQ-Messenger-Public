from assets.modules import *

def read_file(file):
    f = open(file, 'r')
    text = f.read()
    f.close()
    return text

def main():

    PORT = 5051
    if (SERVER := read_file("Client/assets/settings/server.txt")) == "self":
        SERVER = socket.gethostbyname(socket.gethostname())

    client = Client(PORT, SERVER)

    QtWidgets.QApplication.setAttribute(QtCore.Qt.AA_EnableHighDpiScaling, True) #enable highdpi scaling
    QtWidgets.QApplication.setAttribute(QtCore.Qt.AA_UseHighDpiPixmaps, True) #use highdpi icons
    app = QtWidgets.QApplication(sys.argv)

    if client.attempt_connect():
        client.set_window("LOGIN")
    else:
        client.set_window("OFFLINE")

    sys.exit(app.exec_())

if __name__ == '__main__':
	main()