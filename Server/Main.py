from assets.modules import *


def main():

	PORT = 5051
	SERVER = socket.gethostbyname(socket.gethostname())

	server = Server(PORT, SERVER)

if __name__ == '__main__':
	main()