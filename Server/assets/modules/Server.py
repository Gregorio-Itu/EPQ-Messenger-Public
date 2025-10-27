import socket, threading, sqlite3, bcrypt, pickle

class Server(socket.socket):

	def __init__(self, PORT, SERVER):

		super().__init__(socket.AF_INET, socket.SOCK_STREAM)

		self.HEADER = 64
		self.SERVER = SERVER
		self.PORT = PORT
		self.FORMAT = 'utf-8'

		self.DATABASE = 'Server/assets/databases/Userdata.db'

		self.user_addresses = {}
		self.users = {}
		self.load_users()

		self.bind((SERVER, PORT))
		self.start()

	def start(self):

		print("Server starting...")
		self.listen()
		print(f"Server is listening on {self.SERVER}")

		while True:
			conn, addr = self.accept()
			self.user_addresses[addr] = None
			thread = threading.Thread(target=self.handle_client, args=(conn, addr))
			thread.start()
			print(f"Active connections: {threading.activeCount() - 1}")

	def handle_client(self, conn, addr):

		print(f"New connection {addr} connected.")
		try:
			while True:
				msg_length = conn.recv(self.HEADER)
				if msg_length:
					msg_length = int(msg_length)
					msg = conn.recv(msg_length)
					data = pickle.loads(msg)
					action = data["action"]
					arguments = data["arguments"]

					tweet = self.check_action(action, arguments, addr)
					tweet = pickle.dumps(tweet)
					conn.send(tweet)
		except:
			username = self.user_addresses[addr]
			if username != None:
				self.users[username]["online"] = False
			self.user_addresses.pop(addr)
			print(f"CLIENT {addr} HAS DISCONNECTED")
	
	def check_action(self, action, arguments, addr):
		match action:
			case "LOGIN":
				return self.login(arguments[0], arguments[1], addr)
			case "REGISTER":
				return self.register(arguments[0], arguments[1], addr)
			case "FRIEND":
				return self.friend(arguments[0], arguments[1], addr)
			case "MESSAGE":
				return self.message(arguments[0], arguments[1], addr)
			case "UPDATE":
				return self.update(arguments[0], addr)
		return "invalid_action"

	def validate_prelogin(self, username, password):

		if len(username) < 8 or len(username) > 22: 
			return 'username_length'
		elif len(password) < 8 or len(password) > 22: 
			return 'password_length'
		elif username in self.users:
			if self.users[username]["online"]:
				return 'invalid_session'
		return True

	def validate_postlogin(self, username, target):
		if username == target:
			return "self_target"
		elif username == None:
			return 'invalid_self'
		elif target not in self.users:
			return "invalid_target"
		elif username in self.users[target]["blocked"]:
			return 'blocked_target'
		return True

	def change_user_ip(self, addr, username):
		self.user_addresses[addr] = username
		self.users[username]["online"] = True

	def create_user(self, username):
		if username not in self.users:
			self.users[username] = {"online": False, "contacts": [], "blocked": [], "messages": []}

	def load_users(self):
		conn = sqlite3.connect(self.DATABASE)
		c = conn.cursor()
		c.execute(f"""
		SELECT Username
		FROM Users
		""")
		users = c.fetchall()
		conn.close()
		for user in users:
			self.create_user(user[0])



	def login(self, username, password, addr):

		validation = self.validate_prelogin(username, password)
		if validation != True:
			return validation

		try:
			conn = sqlite3.connect(self.DATABASE)
			c = conn.cursor()
			c.execute(f"""
			SELECT Password
			FROM Users
			WHERE Username = '{username}'
			""")
			Ohashed = c.fetchone()[0]
			conn.close()
		except:
			return 'invalid_username'

		salt = Ohashed[0:29]

		hashed = bcrypt.hashpw(password.encode(self.FORMAT), salt)

		if hashed != Ohashed:
			return 'invalid_password'

		self.create_user(username)
		self.change_user_ip(addr, username)

		return True



	def register(self, username, password, addr):

		validation = self.validate_prelogin(username, password)
		if validation != True:
			return validation

		salt = bcrypt.gensalt()
		hashed = bcrypt.hashpw(password.encode(self.FORMAT), salt)

		try:
			conn = sqlite3.connect(self.DATABASE)
			c = conn.cursor()
			c.execute("INSERT INTO Users VALUES(?,?)",(username, hashed))
			conn.commit()
			conn.close()
		except:
			return 'username_taken'

		self.create_user(username)
		self.change_user_ip(addr, username)

		return True

	def message(self, recipient, text, addr):

		username = self.user_addresses[addr]
		validation = self.validate_postlogin(username, recipient)
		if validation != True:
			return validation
		else:
			self.users[recipient]["messages"].append((username, text))
			return True

	def friend(self, friend, action, addr):

		username = self.user_addresses[addr]
		validation = self.validate_postlogin(username, friend)
		if validation != True:
			return validation
			
		match action:
			case "add":
				if friend in self.users[username]["blocked"]:
					self.users[username]["blocked"].remove(friend)
				if friend not in self.users[username]["contacts"]:
					self.users[username]["contacts"].append(friend)
					self.users[friend]["contacts"].append(username)
			case "block":
				if username in self.users[friend]["contacts"]:
					self.users[username]["contacts"].remove(friend)
					self.users[friend]["contacts"].remove(username)
				if friend not in self.users[username]["blocked"]:
					self.users[username]["blocked"].append(friend)
		return True

	def update(self, full, addr):

		username = self.user_addresses[addr]
		if username == None:
			return 'invalid_self'

		tweet = {"messages": self.users[username]["messages"], "online": []}
		contacts = self.users[username]["contacts"]
		for contact in contacts:
			if self.users[contact]["online"]:
				tweet["online"].append(contact)
		if full:
			tweet["contacts"] = contacts
		self.users[username]["messages"] = []
		return tweet
		
		
		
